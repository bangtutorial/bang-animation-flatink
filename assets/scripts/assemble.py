"""Join the generated clips, lay the narration on top and burn the pop captions: the last step of the hand-off workflow.

    python assemble.py --videos video_1.mp4 video_2.mp4 ... --seconds 15,10,15,10,10
                       --narration audio/narration.mp3 --words audio/words.json --out final.mp4
                       [--keep 10.6-15,26.4-28] [--clip-volume 0.4] [--dialogue measured.json OR --lines lines.json] [--fps 24]

--seconds   planned length of each clip (the clay segment lengths); each clip is trimmed to it, so a model's extra
            tenth of a second cannot push the later clips out of sync.
--keep      time windows (seconds on the final timeline) where the clips' own audio plays at full level: a character
            line or a gunshot. Everywhere else it is turned down to --clip-volume under the narration.
--dialogue  measured plan, aligns VO in pauses and mixes native voices. See references/dialogue.md.
--lines     optional JSON list of caption words for character lines that are not in the narration:
            [{"w": "Please", "s": 26.2, "e": 26.5}, ...] (transcribe the clip to get the times).
Clips without an audio track are accepted. Loudness is normalised to -14 LUFS, true peak -1.5 dBTP.
Captions: 2-3 words per card, a new card at punctuation, at a pause over 0.5 s or after three words (captions.py).
"""
import argparse
import json
import os
import subprocess
import sys

ap = argparse.ArgumentParser()
ap.add_argument('--videos', nargs='+', required=True)
lengths = ap.add_mutually_exclusive_group(required=True)
lengths.add_argument('--seconds')
lengths.add_argument('--plan', help='Read retained durations from a locked adaptive plan')
ap.add_argument('--narration', required=True)
ap.add_argument('--words', required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--keep', default='')
ap.add_argument('--clip-volume', type=float, default=0.4)
ap.add_argument('--dialogue', help='JSON cue sheet with actual speech intervals')
ap.add_argument('--lines', default=None)
ap.add_argument('--fps', type=int, default=24)
a = ap.parse_args()

if a.plan:
    from plan_clips import validate
    with open(a.plan, encoding='utf-8-sig') as f:
        plan = json.load(f)
    validate(plan)
    if plan.get('segmentation') != 'locked' or not plan.get('videos'):
        ap.error('Use a VO-locked plan')
    if plan.get('dialogue') and not a.dialogue:
        ap.error('Pass --dialogue with measured native voice intervals for this plan')
    secs = [v['seconds'] for v in plan['videos']]
    if len(a.videos)!=len(secs):
        ap.error('Expected one source per planned clip')
else:
    secs = [float(x) for x in a.seconds.split(',')]
assert len(secs) == len(a.videos), '%d clips but %d lengths' % (len(a.videos), len(secs))
total = sum(secs)
work = os.path.splitext(a.out)[0] + '_work'
os.makedirs(work, exist_ok=True)
run = lambda *c: subprocess.run(list(c), check=True)


def has_audio(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', path],
                       capture_output=True, text=True)
    return bool(r.stdout.strip())


if a.dialogue and a.lines:
    ap.error('Use --dialogue or legacy --lines, never both')
if a.dialogue:
    from dialogue_sync import prepare
    words = prepare(a.dialogue,a.videos,secs,a.narration,a.words,work,a.clip_volume,a.keep,a.fps)

parts = []
for i, (v, s) in enumerate(zip(a.videos, secs), 1):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v],
                               capture_output=True, text=True).stdout.strip())
    if dur < s - 0.05:
        print('WARNING: %s is %.2f s, planned %.2f s: the last frame is held' % (v, dur, s), file=sys.stderr)
    part = os.path.join(work, 'part_%02d.mp4' % i)
    vf = 'fps=%d,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,tpad=stop_mode=clone:stop_duration=2' % a.fps
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', v]
    if not has_audio(v):
        cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']
    cmd += ['-vf', vf, '-af', 'aresample=48000,apad', '-map', '0:v', '-map', '0:a' if has_audio(v) else '1:a', '-t', '%.3f' % s,
            '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-ac', '2', part]
    if a.dialogue:
        # Native sound has already been placed by sample offset. Avoid AAC padding at joins.
        cmd = ['ffmpeg','-v','error','-y','-i',v,'-an','-vf',vf,'-frames:v',str(round(s*a.fps)),
               '-c:v','libx264','-crf','17','-pix_fmt','yuv420p',part]
    run(*cmd)
    parts.append(part)
lst = os.path.join(work, 'concat.txt')
open(lst, 'w', encoding='utf-8').write(''.join("file '%s'\n" % os.path.basename(p) for p in parts))
raw = os.path.join(work, 'joined.mp4')
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', raw)

mix = os.path.join(work, 'mix.wav')
if not a.dialogue:
    # clip audio: low under the narration, full inside the --keep windows
    vol = '%g' % a.clip_volume
    for w in [x for x in a.keep.split(',') if x]:
        t0, t1 = w.split('-')
        vol = 'if(between(t,%s,%s),1,%s)' % (t0, t1, vol)
    mix = os.path.join(work, 'mix.wav')
    run('ffmpeg', '-v', 'error', '-y', '-i', raw, '-i', a.narration, '-filter_complex',
        "[0:a]aresample=48000,volume='%s':eval=frame[bed];[1:a]aresample=48000[vo];"
        "[bed][vo]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" % vol,
        '-map', '[a]', '-ar', '48000', '-t', '%.3f' % total, mix)

    words = json.load(open(a.words, encoding='utf-8'))['words']
    if a.lines:
        lines = json.load(open(a.lines, encoding='utf-8-sig'))
        if any(x['s'] < y['e'] and y['s'] < x['e'] for x in lines for y in words):
            ap.error('Dialogue overlaps VO. Use --dialogue with measured timing to align narration.')
        words = sorted(words + [dict(x,dialogue=1) for x in lines], key=lambda w: w['s'])
groups, n = [], 0
for i, w in enumerate(words):
    n += 1
    last = i == len(words) - 1
    if last or w.get("dialogue") != words[i+1].get("dialogue") or w['w'][-1] in '.,!?' or n == 3 or words[i + 1]['s'] - w['e'] > 0.5:
        groups.append(n)
        n = 0
wj = os.path.join(work, 'caption_words.json')
json.dump({'words': words}, open(wj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
run(sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'captions.py'), '--video', raw, '--vo', mix,
    '--words', wj, '--groups', ','.join(map(str, groups)), '--out', a.out, '--fps', str(a.fps), '--duration', '%.3f' % total)
print('wrote %s  (%.1f s, %d clips, %d caption cards)' % (a.out, total, len(parts), len(groups)))
