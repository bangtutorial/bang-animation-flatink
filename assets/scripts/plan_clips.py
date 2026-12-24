"""Build a VO-aware plan from approved shot boundaries. See references/duration.md."""
import argparse
import json
import math
import re
from pathlib import Path

# Planning presets. Supply verified mode-specific limits in timing before a new render.
PRESETS = {'musevideo20': (4, 30), 'muse20': (4, 30), 'muse2': (4, 30),
           'seedance20': (4, 15), 'seedance20fast': (4, 15),
           'happywan': (1, 45)}


def positive(value, name):
    if type(value) is not int or value < 1:
        raise ValueError(f'{name} must be a positive integer in seconds or units')
    return value


def limits(cfg):
    total = positive(cfg['total_seconds'], 'total_seconds')
    requested = positive(cfg['max_generate_seconds'], 'max_generate_seconds')
    if 'max_images' in cfg: positive(cfg['max_images'], 'max_images')
    if type(cfg.get('allow_padding',False)) is not bool:
        raise ValueError('allow_padding must be a JSON boolean')
    model = re.sub('[^a-z0-9]', '', cfg['model'].lower())
    preset = PRESETS.get(model)
    if not preset and 'model_max' not in cfg:
        raise ValueError('Supply model_max for a custom model or manual tool')
    floor, ceiling = preset or (1, requested)
    output = positive(cfg.get('model_max', ceiling), 'model_max')
    refs = positive(cfg.get('reference_max', output), 'reference_max')
    extra = cfg.get('other_video_seconds', 0)
    if not math.isfinite(extra) or extra < 0:
        raise ValueError('Invalid extra reference time')
    cap = min(requested, output, math.floor(refs-extra))
    minimum = positive(cfg.get('min_generate', floor), 'min_generate')
    if minimum > cap:
        raise ValueError('No valid generation fits the user and model limits')
    if 'allowed_seconds' in cfg:
        allowed = {positive(t,'allowed_seconds') for t in cfg['allowed_seconds']}
        choices = sorted(t for t in allowed if minimum <= t <= cap)
    else:
        choices = range(minimum, cap+1)
    if not choices:
        raise ValueError('No allowed generation duration fits the cap')
    return total, requested, choices


def clock(t):
    return f'{t//60:02d}:{t%60:02d}'


def flat(text):
    return re.sub(r'\W+', ' ', text).strip().casefold()


def check_voices(spec):
    """Characters speak by default. Only an explicit narration_only: true makes a film without lines.

    Returns a note when the film has fewer lines than the default, else None.
    """
    only = spec.get('narration_only', False)
    if type(only) is not bool:
        raise ValueError('narration_only must be a JSON boolean')
    lines = spec.get('dialogue_master') or spec.get('dialogue')
    if not lines and not (spec.get('videos') and spec.get('timing')):        # untimed draft
        lines = [s['line'] for s in spec.get('scenes', []) if s.get('line')]
    if only:
        if lines:
            raise ValueError('narration_only is true but the spec has character lines. Keep one of the two')
        return None
    if not lines:
        raise ValueError('No character speaks in this film. Write lines into dialogue_master (references/dialogue.md, '
                         '"Characters speak by default"). Set "narration_only": true only if the user asked for narration only')
    total = spec.get('timing', {}).get('total_seconds', 0)
    least = int(total/20+.5)                        # one per 20 s: 2 in 30 s, 3 in 60 s, 5 in 90 s, 6 in 120 s
    if len(lines) < least:
        return 'Only %d character line%s in %d s. The default is at least %d, about one per 15-20 s (references/dialogue.md)' % (
            len(lines), 's' if len(lines) > 1 else '', total, least)
    return None


def validate(spec):
    total, requested, options = limits(spec['timing'])
    check_voices(spec)
    videos = spec.get('videos', [])
    end = 0
    for i,v in enumerate(videos,1):
        used = positive(v['seconds'], 'seconds')
        gen = positive(v.get('generate_seconds', used), 'generate_seconds')
        if gen not in options or used > gen:
            raise ValueError(f'V{i}: invalid {used}s edit / {gen}s generation, limit {options[-1]}s')
        if v.get('start',end)!=end or v.get('end',end+used)!=end+used:
            raise ValueError(f'V{i}: timeline gap or overlap')
        if len(v.get('attach',[])) > spec['timing'].get('max_images',math.inf):
            raise ValueError(f'V{i}: too many image references')
        if v.get('prompt'):
            if re.search(r'\{(?:GENERATE_SECONDS|SECONDS)\}|\b(?:max(?:imum)? (?:clip |generation )?duration|total duration|project settings|total runtime)\b',v['prompt'],re.I):
                raise ValueError(f'V{i}: remove template placeholders and project-level settings')
            if spec.get('segmentation')!='locked':
                raise ValueError('Lock segmentation on measured VO before adding prompts')
            length=re.search(r'(?<![\d.])(\d+)\s*(?:seconds?|s)\b',v['prompt'][:110],re.I)
            for a,b in re.findall(r'(?<![0-9.])(\d+(?:\.\d+)?)\s*[–—-]\s*(\d+(?:\.\d+)?)\s*(?:seconds?|s)\b',v['prompt'],re.I):
                if not 0<=float(a)<float(b)<=gen:
                    raise ValueError(f'V{i}: timestamp {a}–{b} outside local clip')
            if not length or int(length[1])!=gen:
                raise ValueError(f'V{i}: include the generation length {gen} seconds in the prompt opening')
        end += used
    if videos and any(v.get('prompt') for v in videos) and not all(v.get('prompt') for v in videos):
        raise ValueError('Finish all prompts or keep all clips at preview stage')
    if spec.get('segmentation')=='draft' and spec.get('preview'):
        raise ValueError('Lock timing before exporting a preview')
    if videos and end!=total:
        raise ValueError(f'Planned {end}s, expected {total}s')
    if videos:
        for cue in spec.get('dialogue', []):
            i=positive(cue['clip'],'clip')
            if i>len(videos) or not 0<=cue['start']<cue['end']<=videos[i-1]['seconds']:
                raise ValueError('Dialogue outside the retained clip')
            prompt=videos[i-1].get('prompt')
            if prompt and flat(cue['text']) not in flat(prompt):
                raise ValueError(f'V{i}: the prompt does not contain the line of {cue["speaker"]}: {cue["text"]}')
    return total,requested,options[-1]


def plan(spec, voice=None):
    cfg=spec['timing']
    total,requested,options=limits(cfg)
    cap=options[-1]
    guard=cfg.get('cut_guard',.05)
    if not 0<=guard<1: raise ValueError('cut_guard must be in [0,1)')
    words=[] if voice is None else voice['words']
    if voice is not None:
        if not words or abs(voice.get('duration',total)-total)>.1:
            raise ValueError('Fit narration and dialogue to the target first, then remeasure word times')
        prev=0
        for w in words:
            if not prev<=w['s']<w['e']<=total:
                raise ValueError('Check VO word order and total duration')
            prev=w['s']
    if spec.get('dialogue') and not spec.get('dialogue_master'):
        raise ValueError('Convert existing clip-local dialogue into dialogue_master before replanning')
    lines=sorted(spec.get('dialogue_master',[]),key=lambda c:c['start'])
    prev=0
    for line in lines:
        if not (prev<=line['start']<line['end']<=total):
            raise ValueError('Check master dialogue overlap or duration')
        if 'actual' in line or 'source' in line:
            raise ValueError('Measured native timings belong to the final locked edit')
        prev=line['end']
    protected=[(w['s'],w['e']) for w in words]+[(c['start'],c['end']) for c in lines]
    for cue in lines:
        if not cue.get('speaker') or not cue.get('text'):
            raise ValueError('Master dialogue needs speaker and text')
    if voice is not None:
        for line in lines:
            if any(w['s']<line['end'] and line['start']<w['e'] for w in words):
                raise ValueError('Resolve VO and dialogue overlap with dialogue_sync.py first')
    scenes=spec['scenes']
    shots=spec.get('shots') or [dict(s,scene=i) for i,s in enumerate(scenes,1)]
    if not shots or sorted(set(x['scene'] for x in shots))!=list(range(1,len(scenes)+1)):
        raise ValueError('Each scene needs at least one shot, numbered from 1')
    n=len(shots)
    targets=[0]
    candidates=[[0]]
    kinds=['required']
    for i,shot in enumerate(shots,1):
        t=shot['end']
        if not targets[-1]<t<=total or (i==n and t!=total):
            raise ValueError('Shot ends must increase and finish at total_seconds')
        targets.append(t)
        kind=shot.get('cut','scene' if i==n or shots[i]['scene']!=shot['scene'] else 'shot')
        if kind not in ('required','scene','shot','never'):
            raise ValueError('Invalid cut type')
        kinds.append(kind)
        if i==n:
            candidates.append([total])
            break
        # A flexible handle is permitted only when explicitly declared before clay.
        slack=shot.get('slack',0)
        if not 0<=slack<=cap: raise ValueError('Invalid boundary slack')
        lo=max(1,math.ceil(t-slack),math.floor(targets[-2])+1)
        hi=min(total-1,math.floor(t+slack),math.ceil(shots[i]['end'])-1)
        if words and 'after_words' in shot:
            k=shot['after_words']
            if not isinstance(k,int) or not 0<k<len(words):
                raise ValueError('Check after_words at shot '+str(i))
            lo=max(lo,math.ceil(words[k-1]['e']+guard))
            hi=min(hi,math.floor(words[k]['s']-guard))
        safe=[x for x in range(lo,hi+1) if not any(a-guard<x<b+guard for a,b in protected)]
        if kind=='required' and not safe:
            raise ValueError(f'Shot {i}: mandatory cut at {t}s has no safe VO gap. Adjust the staging or pause.')
        candidates.append([] if kind=='never' else safe)
    # Shortest path over verified edges. A scene discontinuity costs more than an extra job.
    # Optional shot cuts cost more than keeping a travelling passage in one clip.
    best={(0,0):(0,[])}
    for i in range(n):
        for start in candidates[i]:
            if (i,start) not in best: continue
            base,path=best[i,start]
            refs=[]
            for j in range(i+1,n+1):
                if j>i+1 and kinds[j-1]=='required': break
                shot=shots[j-1]
                for f in shot.get('refs',scenes[shot['scene']-1].get('refs',[])):
                    if f not in refs:refs.append(f)
                if len(refs)>cfg.get('max_images',math.inf):break
                if targets[j-1]>=start+cap:break
                for end in candidates[j]:
                    used=end-start
                    if used<=0 or used>cap:continue
                    gen=used if used in options else next((d for d in options if d>=used),None)
                    if gen is None or (gen!=used and not cfg.get('allow_padding',False)):continue
                    # Enforce positive duration even with flexible adjacent cuts.
                    if j>i+1 and (targets[i+1]<=start or targets[j-1]>=end):continue
                    penalty=4 + 6*sum(x=='scene' for x in kinds[i+1:j])
                    penalty+=2*(kinds[j]=='shot')+abs(end-targets[j])+.9*(gen-used)
                    penalty+=max(0,min(6,cap/2)-used)*2
                    if end!=total and words:
                        silence=min(min(abs(end-w['s']),abs(end-w['e'])) for w in words)
                        penalty+=max(0,.25-silence)*3
                    cost=base+penalty
                    if (j,end) not in best or cost<best[j,end][0]:
                        best[j,end]=(cost,path+[(i,j,start,end,gen,refs.copy())])
    if (n,total) not in best:
        reach=max(end for _,end in best)
        raise ValueError(f'No safe split beyond {reach}s under {cap}s. Review shot handles, VO gaps, references or supported durations. Add a motivated cut before locking clay.')
    videos=[]
    dialogue=[]
    for idx,(i,j,a,b,g,refs) in enumerate(best[n,total][1],1):
        ids=list(dict.fromkeys(s['scene'] for s in shots[i:j]))
        local=[]
        for k in range(i,j):
            local.append(dict(scene=shots[k]['scene'],start=round((a if k==i else targets[k])-a,4),
                              end=round((b if k+1==j else targets[k+1])-a,4),move=shots[k].get('move','')))
        v=dict(id=f'V{idx}',start=a,end=b,seconds=b-a,generate_seconds=g,
               title=' / '.join(scenes[u-1].get('title',f'Scene {u}') for u in ids),
               range=clock(a)+'–'+clock(b),scene_ids=ids,shots=local,
               moves=' · '.join(o['move'] for o in local if o['move']),
               clay=f'clay/clay_v{idx}_ref.mp4',attach=refs,out=f'video_{idx}.mp4')
        videos.append(v)
        for c in lines:
            if a<=c['start']<b:
                scene=next(o['scene'] for o in local if o['start']<=round(c['start']-a,4)<o['end'])
                dialogue.append(dict(c,scene=scene,clip=idx,start=round(c['start']-a,5),end=round(c['end']-a,5)))
    result=dict(spec,videos=videos,dialogue=dialogue,segmentation='locked' if voice else 'draft')
    result.pop('preview',None)
    validate(result)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('spec')
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--words')
    mode.add_argument('--draft',action='store_true')
    p.add_argument('--out',required=True)
    p.add_argument('--narration',help='Dry VO for automatic master dialogue preflight with --words')
    p.add_argument('--sync-dir',help='Destination for VO preflight files')
    args=p.parse_args()
    def read(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    try:
        if Path(args.out).resolve() in [Path(x).resolve() for x in [args.spec,args.words,args.narration] if x]:
            p.error('Choose a separate output. A replan clears previous previews and prompts.')
        spec=read(args.spec)
        note=check_voices(spec)
        voice=read(args.words) if args.words else None
        if args.narration or args.sync_dir:
            if not (args.narration and args.sync_dir and voice):
                p.error('For dialogue preflight supply --words, --narration and --sync-dir together')
            from dialogue_sync import align, windows
            total,_,_=limits(spec['timing'])
            master=dict(spec,dialogue=[dict(c,clip=1) for c in spec['dialogue_master']])
            cues=windows(master,[total],False)
            words=align(args.narration,voice['words'],cues,total,args.sync_dir,
                        spec.get('guard',.10),spec.get('max_shift',.85),spec.get('threshold_db',-46))
            voice=dict(duration=total,words=words)
        result=plan(spec,voice)
        Path(args.out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(result['segmentation'], 'Edit seconds:', ','.join(str(v['seconds']) for v in result['videos']))
        print('Generate:', ','.join(str(v['generate_seconds']) for v in result['videos']))
        print('Character lines:', len(result['dialogue']) or 'none (narration only)')
        if note: print('NOTE:', note)
    except (KeyError,ValueError,TypeError) as e:p.error(str(e))

