"""Dialogue-safe narration. Times are in seconds, measured on the final picture.
See references/dialogue.md. Uses the existing numpy and ffmpeg dependencies.
"""
import argparse
import json
import math
import subprocess
import wave
from pathlib import Path

import numpy as np

RATE = 48000
HOP = 480


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def save(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf8')


def sample(t):
    return round(float(t) * RATE)


def windows(plan, durations, actual):
    """Translate one-based clip numbers + local cues exactly once."""
    if not durations or any(not math.isfinite(d) or d<=0 for d in durations):
        raise ValueError("Supply positive segment durations")
    rows = []
    for cue in plan['dialogue']:
        i = cue['clip'] - 1
        if not 0 <= i < len(durations):
            raise ValueError('Invalid clip number: %s' % cue['clip'])
        if not cue['speaker'].strip() or not cue['text'].strip():
            raise ValueError('Supply a speaker and the spoken text')
        start, end = cue['start'], cue['end']
        if not 0 <= start < end <= durations[i]:
            raise ValueError('Invalid planned window: %s' % cue)
        offset = sum(durations[:i])
        if actual:
            if 'actual' not in cue:
                raise ValueError('Measure the generated line after picture edits: %s' % cue['text'])
            start, end = cue['actual']
        if not 0 <= start < end <= durations[i]:
            raise ValueError('Check line against trimmed clip length: %s' % cue)
        rows.append(dict(cue, s=round(offset+start, 6), e=round(offset+end, 6),
                         anchor=offset+(cue['start']+cue['end'])/2))
    if not rows:
        raise ValueError('Empty dialogue list. Use normal assembly for narration only.')
    rows.sort(key=lambda x:x['anchor'])
    for prev, cur in zip(rows, rows[1:]):
        if prev["clip"]==cur["clip"] and prev["end"]>cur["start"]:
            raise ValueError("Planned dialogue overlaps. Give each speaker their own window.")
        if prev['e'] > cur['s']:
            raise ValueError('Character lines overlap or are out of order. Repair native audio and picture together.')
    return rows


def detect(audio, db):
    """Return voice/activity islands, treating brief intra-word pauses as speech."""
    blocks = np.pad(audio, ((0, -len(audio) % HOP), (0, 0))).reshape(-1, HOP*2)
    active = np.max(np.abs(blocks.astype(float)), axis=1) > 32768 * 10**(db/20)
    edges = np.flatnonzero(np.diff(np.r_[False, active, False])).reshape(-1, 2)
    spans = []
    for s, e in edges:
        if spans and s*HOP-spans[-1][1] < 16*HOP:
            spans[-1][1] = int(e*HOP)
        else:
            spans.append([int(s*HOP), int(e*HOP)])
    if not spans:
        raise ValueError('No audible narration found')
    return spans


def align(narration, words, rows, total, folder, guard=.10, max_shift=.85, db=-46):
    """Place intact phrases in gaps between reserved cues. Never trim or duck speech."""
    if not (0 <= guard <= 2 and 0 <= max_shift and -80 <= db <= -25):
        raise ValueError('Check guard, max_shift or threshold_db')
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',str(narration),'-vn',
                                   '-ar',str(RATE),'-ac','2','-f','s16le','-'])
    audio = np.frombuffer(raw, dtype='<i2').reshape(-1,2)
    spans = detect(audio, db)
    if not words:
        raise ValueError('Provide corrected narrator word timestamps')
    out = np.zeros((sample(total),2),dtype='<i2')
    gap = sample(guard)
    boundaries = [0]
    for row in rows:
        # after_words is a count on the original full VO, not a local word index.
        n = row.get('after_words')
        if n is not None:
            if not isinstance(n,int) or not 0 <= n <= len(words):
                raise ValueError('Invalid after_words count')
            pivot = (words[n-1]['e']+words[n]['s'])/2 if 0<n<len(words) else (0 if n==0 else len(audio)/RATE)
        else:
            pivot = row['anchor']
        # Select the nearest real phrase break, including the two ends.
        q = sample(pivot)
        pauses = list(zip([0]+[e for s,e in spans],[s for s,e in spans]+[len(audio)]))
        j = min(range(len(pauses)),key=lambda k:max(pauses[k][0]-q,q-pauses[k][1],0))
        if j < boundaries[-1] or max(pauses[j][0]-q,q-pauses[j][1]) > sample(max_shift):
            raise ValueError('No nearby VO pause for '+row['text']+'. Check after_words or split the VO at a real pause.')
        boundaries.append(j)
    boundaries.append(len(spans))
    moves = []
    for k,(first,last) in enumerate(zip(boundaries,boundaries[1:])):
        lo = sample(rows[k-1]['e'])+gap if k else 0
        hi = sample(rows[k]['s'])-gap if k<len(rows) else len(out)
        # Backward pass reserves space for later phrases. Keep at least 60 ms between them.
        latest = {}
        for j in reversed(range(first,last)):
            s,e = spans[j]
            latest[j] = hi-(e-s)
            hi = latest[j]-6*HOP
        for j in range(first,last):
            s,e = spans[j]
            if lo > latest[j]:
                raise ValueError('VO cannot fit around %.3fs (short by %.3fs). Move the native line WITH its shot or revise the pause.' % (s/RATE,(lo-latest[j])/RATE))
            at = min(max(s,lo),latest[j])
            if abs(at-s)>sample(max_shift):
                raise ValueError('VO shift exceeds limit at %.3fs. Review the edit.' % (s/RATE))
            moves.append((s,e,at))
            lo = at+(e-s)+6*HOP
    # Keep a small skirt of quiet audio and fade only inside it.
    for s,e,at in moves:
        left=min(HOP,s,at)
        right=max(0,min(HOP,len(audio)-e,len(out)-at-(e-s)))
        piece=audio[s-left:e+right].copy()
        if left: piece[:left]=(piece[:left]*np.linspace(0,1,left)[:,None]).astype('<i2')
        if right: piece[-right:]=(piece[-right:]*np.linspace(1,0,right)[:,None]).astype('<i2')
        out[at-left:at-left+len(piece)]=piece
    shifted=[]
    owners=[]
    for w in words:
        a,b=sample(w['s']),sample(w['e'])
        if a<0 or a>=b or a>len(audio):
            raise ValueError('Check VO timestamp: %s' % w)
        j=max(range(len(moves)),key=lambda n:min(b,moves[n][1])-max(a,moves[n][0]))
        s,e,at=moves[j]
        owners.append(j)
        x,y=max(s,a),min(e,b)
        if x>=y:
            raise ValueError('Word outside measured speech. Correct its times: %s'%w)
        shifted.append(dict(w,s=round((at+x-s)/RATE,5),e=round((at+y-s)/RATE,5)))
    for row,j in zip(rows,boundaries[1:]):
        n=sum(owner<j for owner in owners)
        if row.get('after_words',n)!=n:
            raise ValueError('VO break for %s falls after word %d. Check word timing or choose a different break.'%(row['text'],n))
        if np.any(np.abs(out[sample(row['s']):sample(row['e'])].astype(int))>32768*10**(db/20)):
            raise ValueError('VO detected under '+row['text'])
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    with wave.open(str(folder/'narration_sync.wav'),'wb') as f:
        f.setparams((2,2,RATE,0,'NONE','not compressed'))
        f.writeframes(out.tobytes())
    report={'duration':total,'guard':guard,'dialogue':rows,'phrases':[
        {'source':[s/RATE,e/RATE],'output':[at/RATE,(at+e-s)/RATE],'shift':(at-s)/RATE} for s,e,at in moves]}
    save(folder/'sync_report.json',report)
    save(folder/'words_sync.json',{'duration':total,'words':shifted})
    return shifted


def caption_lines(rows):
    lines=[]
    for i,row in enumerate(rows):
        tokens=row['text'].split()
        for j,word in enumerate(tokens):
            dt=(row['e']-row['s'])/len(tokens)
            lines.append(dict(w=word,s=row['s']+j*dt,e=row['s']+(j+1)*dt,dialogue=i+1))
    return lines


def prepare(plan_path, videos, secs, narration, word_file, work, bed, keep, fps):
    """Preflight the final windows and mix each clip at its exact frame offset."""
    plan=load(plan_path)
    cues=windows(plan,secs,True)
    total=sum(secs)
    if any(abs(d*fps-round(d*fps))>1e-5 for d in secs):
        raise ValueError('Align clip durations to frames')
    words=align(narration,load(word_file)['words'],cues,total,work,plan.get('guard',.10),
                plan.get('max_shift',.85),plan.get('threshold_db',-46))
    with wave.open(str(Path(work)/'narration_sync.wav'),'rb') as f:
        mix=np.frombuffer(f.readframes(f.getnframes()),'<i2').reshape(-1,2).astype(np.float32)/32768
    markers=[(r['s'],r['e'],float(r.get('gain',1.0))) for r in cues]
    for pair in keep.split(','):
        if pair:
            a,b=map(float,pair.split('-'))
            markers.append((a,b,1.0))
    for i,video in enumerate(videos):
        start=sample(sum(secs[:i]))
        stop=sample(sum(secs[:i+1]))
        if not subprocess.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_entries',
                                        'stream=index','-of','csv=p=0',video]).strip():
            if any(r['clip']==i+1 for r in cues):
                raise ValueError('Missing native dialogue track: '+video)
            continue
        raw=subprocess.check_output(['ffmpeg','-v','error','-i',video,'-map','0:a:0','-t',str(secs[i]),
                                      '-ac','2','-ar',str(RATE),'-f','f32le','-'])
        audio=np.frombuffer(raw,'<f4').reshape(-1,2)[:stop-start]
        gain=np.zeros(len(audio),dtype=np.float32)
        for a,b,level in markers:
            if not (0<=a<b<=total and 0<level<=10):
                raise ValueError('Invalid native sound window or gain')
            left,right=sample(a)-start,sample(b)-start
            if right<=0 or left>=stop-start: continue
            if any(r['clip']==i+1 and r['s']==a for r in cues):
                if right>len(audio) or np.max(np.abs(audio[left:right]))<.0001:
                    raise ValueError('Missing audio in measured dialogue: '+video)
            fade=sample(.045)
            idx=np.arange(max(0,left-fade),min(len(audio),right+fade))
            ramp=np.clip(np.minimum(idx-left,right-idx)/fade+1,0,1)
            gain[idx]=np.maximum(gain[idx],bed+(level-bed)*ramp)
        mix[start:start+len(audio)]+=audio*np.maximum(gain,bed)[:,None]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(RATE),'-ac','2','-i','-',
                    '-af','loudnorm=I=-14:TP=-1.8:LRA=11,aresample=48000,apad','-t',str(total),
                    str(Path(work)/'mix.wav')],input=mix.astype('<f4').tobytes(),check=True)
    return sorted(words+caption_lines(cues),key=lambda w:w['s'])



if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['narration','words','dialogue','seconds','out']:
        p.add_argument('--'+key,required=True)
    p.add_argument('--actual',action='store_true')
    a=p.parse_args()
    plan=load(a.dialogue)
    secs=[float(x) for x in a.seconds.split(',')]
    rows=windows(plan,secs,a.actual)
    align(a.narration,load(a.words)['words'],rows,sum(secs),a.out,plan.get('guard',.10),
          plan.get('max_shift',.85),plan.get('threshold_db',-46))
    print('Checked %d windows. See %s/sync_report.json'%(len(rows),a.out))
