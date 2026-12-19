"""Compare the hard cuts of a generated video with the clay previs cut times.

python cut_check.py --video gen.mp4 --cuts 1.8,3.3,5.7,7.2,9.0,10.9,13.0 [--fps 24]

Cuts are detected from the mean absolute difference of consecutive 72x128 grey frames (threshold: 97th percentile, at least
18), merged when closer than 0.4 s. For each clay cut the nearest detected cut and the offset are printed. Seedance 2.0 with a
clay reference landed within +-0.04 s; above ~0.3 s the model did not follow the clay there. Fast camera moves can add extra
detections; judge them on a contact sheet.
"""
import argparse
import subprocess

import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--video', required=True)
ap.add_argument('--cuts', required=True)
ap.add_argument('--fps', type=int, default=24)
a = ap.parse_args()

raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.video, '-vf', 'scale=72:128,format=gray', '-r', str(a.fps),
                      '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 128, 72).astype(float)
d = np.abs(np.diff(fr, axis=0)).mean((1, 2))
thr = max(18.0, float(np.percentile(d, 97)))
found = []
for i, v in enumerate(d):
    t = (i + 1) / a.fps
    if v > thr and (not found or t - found[-1] > 0.4):
        found.append(t)
print('detected cuts:', [round(t, 2) for t in found])
worst = 0.0
for c in [float(x) for x in a.cuts.split(',')]:
    near = min(found, key=lambda t: abs(t - c)) if found else None
    off = None if near is None else near - c
    worst = max(worst, abs(off) if off is not None else 99)
    print('clay %6.2f s -> video %s  (offset %s)' % (c, '%.2f' % near if near is not None else '-',
                                                    '%+.2f s' % off if off is not None else 'n/a'))
print('worst offset: %.2f s' % worst)
