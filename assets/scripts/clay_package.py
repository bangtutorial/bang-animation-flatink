"""Turn exported clay frames into what the hand-off needs: one preview with narration, one reference clip per video.

    python clay_package.py --frames clay/frames --segments 15,10,15,10,10 --narration audio/narration.mp3 --out clay
                           [--fps 24] [--blur 7] [--pattern f_%04d.png]

Writes into --out:
  preview.mp4          the whole block-out, sharp, WITH the narration: the user watches this before any video is made
  clay_v1_ref.mp4 ...  one clip per video, silent and blurred (gblur): the video reference to attach
Segment lengths are whole seconds (4-15 each for Seedance 2.0) and must add up to the number of exported frames / fps.
The blur keeps positions, silhouettes and the camera move readable and removes the crisp edges a video model would copy.
"""
import argparse
import glob
import os
import subprocess

ap = argparse.ArgumentParser()
ap.add_argument('--frames', required=True)
ap.add_argument('--segments', required=True)
ap.add_argument('--narration', required=True)
ap.add_argument('--out', default='clay')
ap.add_argument('--fps', type=int, default=24)
ap.add_argument('--blur', type=float, default=7)
ap.add_argument('--pattern', default='f_%04d.png')
a = ap.parse_args()

segs = [int(x) for x in a.segments.split(',')]
n = len(glob.glob(os.path.join(a.frames, '*.png')))
need = sum(segs) * a.fps
assert n >= need, 'only %d frames exported, %d s x %d fps needs %d' % (n, sum(segs), a.fps, need)
os.makedirs(a.out, exist_ok=True)
src = os.path.join(a.frames, a.pattern)
enc = ['-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart']
run = lambda *c: subprocess.run(['ffmpeg', '-v', 'error', '-y'] + list(c), check=True)

run('-framerate', str(a.fps), '-i', src, '-i', a.narration, '-frames:v', str(need), '-map', '0:v', '-map', '1:a',
    *enc, '-c:a', 'aac', '-b:a', '160k', '-t', str(sum(segs)), os.path.join(a.out, 'preview.mp4'))
start = 0
for i, s in enumerate(segs, 1):
    out = os.path.join(a.out, 'clay_v%d_ref.mp4' % i)
    run('-framerate', str(a.fps), '-start_number', str(start), '-i', src, '-frames:v', str(s * a.fps),
        '-vf', 'gblur=sigma=%g' % a.blur, *enc, out)
    print('%s  %d s  (frames %d-%d)' % (out, s, start, start + s * a.fps - 1))
    start += s * a.fps
print(os.path.join(a.out, 'preview.mp4'), ' %d s with narration' % sum(segs))
