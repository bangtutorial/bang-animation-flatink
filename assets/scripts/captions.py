"""Burn flatink pop captions (2-3 words per card) into a video and mux the VO.

python captions.py --video gen.mp4 --vo vo.mp3 --words vo_whisper.json --groups 2,2,3,2 --out final.mp4
                   [--fps 24] [--size 90] [--duration 15]

--words: JSON {"words": [{"w": "Grace", "s": 0.0, "e": 0.32}, ...]} (Whisper word times, seconds)
--groups: words per caption card, chosen so each card is a natural phrase; must sum to the word count.
Style: Montserrat ExtraBold (falls back to the system font if missing), mustard RGB(225,168,4), black outline 4.5, shadow 3,
centred at (540,1535) on 1080x1920, pop 60% -> 112% -> 100% in 160 ms, cards start on their first word, no fade.
"""
import argparse
import json
import os
import subprocess

ap = argparse.ArgumentParser()
ap.add_argument('--video', required=True)
ap.add_argument('--vo', required=True)
ap.add_argument('--words', required=True)
ap.add_argument('--groups', required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--fps', type=int, default=24)
ap.add_argument('--size', type=int, default=90)
ap.add_argument('--duration', type=float, default=None)
a = ap.parse_args()

words = json.load(open(a.words, encoding='utf-8'))['words']
groups = [int(g) for g in a.groups.split(',')]
assert sum(groups) == len(words), 'groups sum %d != %d words' % (sum(groups), len(words))
dur = a.duration
if dur is None:
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.video],
                               capture_output=True, text=True).stdout.strip())


def ts(t):
    t = max(0.0, t)
    return '%d:%02d:%05.2f' % (int(t // 3600), int(t % 3600 // 60), t % 60)


chunks, i = [], 0
for n in groups:
    chunks.append(words[i:i + n])
    i += n
POP = '\\fscx60\\fscy60\\t(0,90,\\fscx112\\fscy112)\\t(90,160,\\fscx100\\fscy100)'
events = []
for k, c in enumerate(chunks):
    start = c[0]['s']
    end = chunks[k + 1][0]['s'] if k + 1 < len(chunks) else min(dur, c[-1]['e'] + 0.9)
    if k+1<len(chunks) and c[0].get('dialogue')!=chunks[k+1][0].get('dialogue'):
        end=min(end,c[-1]['e']+.14)
    text = ' '.join(w['w'] for w in c)
    if c[0].get('dialogue'):
        text=r'{\1c&HFFFFFF&}'+text
    events.append('Dialogue: 0,%s,%s,Cap,,0,0,0,,{\\pos(540,1535)%s}%s' % (ts(start), ts(end), POP, text))

ass = os.path.splitext(a.out)[0] + '.ass'
with open(ass, 'w', encoding='utf-8') as f:
    f.write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n')
    f.write('[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, '
            'Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, '
            'MarginR, MarginV, Encoding\n')
    f.write('Style: Cap,Montserrat ExtraBold,%d,&H0004A8E1,&H0004A8E1,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,4.5,3,5,'
            '40,40,40,1\n\n' % a.size)
    f.write('[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    f.write('\n'.join(events) + '\n')

ass_dir, ass_name = os.path.split(os.path.abspath(ass))
fonts = 'C\\:/Windows/Fonts' if os.name == 'nt' else '/usr/share/fonts'
vf = ("setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=%d,"
      "subtitles=%s:fontsdir='%s',format=yuv420p" % (a.fps, ass_name, fonts))
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', os.path.abspath(a.video), '-i', os.path.abspath(a.vo), '-vf', vf,
       '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-c:a', 'aac', '-b:a', '192k',
       '-af', 'apad', '-t', '%.3f' % dur, '-movflags', '+faststart', os.path.abspath(a.out)]
subprocess.run(cmd, check=True, cwd=ass_dir)
for c in chunks:
    print('%6.2f  %s' % (c[0]['s'], ' '.join(w['w'] for w in c)))
print('->', a.out)
