"""Move complete native speech + picture together. Retime only reviewed non-speaking intervals."""
import argparse
import math
import subprocess
from pathlib import Path
from dialogue_sync import load, save, windows


def repair(src, dst, cues, duration, fps):
    # Quantize on the approved frame grid; carry a short lip handle on both sides.
    n = round(duration*fps)
    if not math.isclose(n, duration*fps):
        raise ValueError('Use frame-aligned clip duration')
    chunks=[]
    a=b=0
    for cue in sorted(cues,key=lambda c:c['start']):
        start,end=cue['source']
        if not 0 <= start < end <= duration:
            raise ValueError('Invalid source span')
        first=max(0,math.floor(start*fps)-1)
        last=min(n,math.ceil(end*fps)+1)
        delta=round((cue['start']-start)*fps)
        new=first+delta
        if first<a or new<b or last+delta>n:
            raise ValueError('Insufficient handles. Review dialogue spacing or leave picture intact and fit VO.')
        chunks.extend([(a,first,new-b),(first,last,last-first)])
        cue['actual']=[round(t+delta/fps,6) for t in [start,end]]
        a,b=last,last+delta
    chunks.append((a,min(n,a+n-b),n-b))  # trim excess silent tail only
    filters=[]
    labels=[]
    for i,(start,end,length) in enumerate(chunks):
        if start==end and length==0:
            continue
        if length<=0 or not .5 <= (end-start)/length <= 2:
            raise ValueError('Unsafe transition at %.3fs. Edit a non-speaking hold manually or use unchanged A/V.'%(start/fps))
        ratio=(end-start)/length
        v=f'[0:v]fps={fps},trim=start_frame={start}:end_frame={end},settb=AVTB,setpts=(PTS-STARTPTS)/{ratio},fps={fps},tpad=stop_mode=clone:stop_duration=1,trim=end_frame={length},setpts=PTS-STARTPTS[v{i}]'
        tempo='' if length==end-start else f'atempo={ratio},'
        sound=(f'[0:a]aresample=48000,atrim=start={start/fps}:end={end/fps},asetpts=PTS-STARTPTS,'
               f'{tempo}apad,atrim=end_sample={round(length*48000/fps)},'
               f'afade=t=in:d=0.004,afade=t=out:st={length/fps-.004}:d=0.004[a{i}]')
        filters.extend([v,sound])
        labels.append(f'[v{i}][a{i}]')
    filters.append(''.join(labels)+f'concat=n={len(labels)}:v=1:a=1[v][a]')
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',';'.join(filters),
                    '-map','[v]','-map','[a]','-c:v','libx264','-crf','15','-preset','fast',
                    '-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',str(dst)],check=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--videos',nargs='+',required=True)
    ap.add_argument('--seconds',required=True)
    ap.add_argument('--fps',type=int,default=24)
    ap.add_argument('--dialogue',required=True)
    ap.add_argument('--out',required=True)
    a=ap.parse_args()
    secs=list(map(float,a.seconds.split(',')))
    if len(secs)!=len(a.videos): ap.error('Pass one duration per clip')
    plan=load(a.dialogue)
    windows(plan,secs,False)
    folder=Path(a.out)
    folder.mkdir(exist_ok=True,parents=True)
    outputs=[]
    for i,(v,d) in enumerate(zip(a.videos,secs),1):
        cues=[c for c in plan['dialogue'] if c['clip']==i]
        if any('source' in c for c in cues):
            if any('source' not in c for c in cues):
                ap.error('Supply every measured source line on an edited clip')
            dst=folder/f'aligned_{i:02d}.mkv'
            if dst.resolve()==Path(v).resolve(): ap.error('Use another output folder')
            repair(v,dst,cues,d,a.fps)
            outputs.append(str(dst))
        else:
            outputs.append(v)
    windows(plan,secs,True)
    save(folder/'measured.json',plan)
    print('Check cuts, lips and measured.json before assembly. Video inputs:',outputs)


