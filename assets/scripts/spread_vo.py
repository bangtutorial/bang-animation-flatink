"""Open a gap in the narration for every character line and spread the phrases over the target length.

    python spread_vo.py spec.json --narration audio/narration.mp3 --words audio/words.json --out planned [--write]

A recording usually runs on without room for the characters. This tool keeps every spoken phrase intact at its natural
speed, puts each `dialogue_master` line after narrator word number `after_words`, and shares the remaining silence over the
other pauses in proportion to their recorded length. It writes narration_timed.wav, words_timed.json and
dialogue_timed.json to --out. --write also stores the new start/end values in dialogue_master of the spec.
From then on use the timed pair as the recording in every later command. See references/dialogue.md.
"""
import argparse
import subprocess
import wave
from pathlib import Path

import numpy as np

from dialogue_sync import HOP, RATE, detect, load, sample, save


def owners(words, spans):
    """Index of the measured phrase that holds each word."""
    out = []
    for w in words:
        a, b = sample(w['s']), sample(w['e'])
        best = max(range(len(spans)), key=lambda j: (min(b, spans[j][1])-max(a, spans[j][0]), -j))
        if min(b, spans[best][1]) <= max(a, spans[best][0]):
            raise ValueError('Word outside measured speech. Correct its times: %s' % w)
        out.append(best)
    return out


def breaks(lines, words, spans, own):
    """Phrase break (0..number of phrases) for each line, from its after_words count."""
    pause = [(spans[j][0]-spans[j-1][1])/RATE for j in range(1, len(spans))]
    count = {j: sum(o < j for o in own) for j in range(len(spans)+1)}
    out = []
    for line in lines:
        n = line.get('after_words')
        if type(n) is not int or not 0 <= n <= len(words):
            raise ValueError('Give %r the number of narrator words spoken before it (after_words, 0–%d)' % (line['text'], len(words)))
        hits = [j for j, c in count.items() if c == n]
        if not hits:
            near = sorted(set(count.values()), key=lambda c: abs(c-n))[:2]
            raise ValueError('The narrator does not pause after word %d (%r), so %r has no place. Nearest pauses: %s' % (
                n, words[n-1]['w'], line['text'],
                ' or '.join('after word %d%s' % (c, ' (%r)' % words[c-1]['w'] if c else '') for c in sorted(near))))
        out.append(max(hits, key=lambda j: pause[j-1] if 0 < j < len(spans) else 9))
    if out != sorted(out):
        raise ValueError('Put dialogue_master in story order')
    return out


def layout(spans, lines, at, total, lead=.3, tail=.6, air=.35, between=.3, max_pause=1.3):
    """Start time of each phrase and each line, in seconds."""
    n = len(spans)
    length = [(e-s)/RATE for s, e in spans]
    pause = {j: (spans[j][0]-spans[j-1][1])/RATE for j in range(1, n)}
    held = {j: [i for i, b in enumerate(at) if b == j] for j in set(at)}
    block = {j: sum(lines[i]['end']-lines[i]['start'] for i in ids)+between*(len(ids)-1)+air*(2 if 0 < j < n else 1)
             for j, ids in held.items()}
    plain = [j for j in pause if j not in held]
    free = total-lead-tail-sum(length)-sum(block.values())
    least = sum(min(pause[j], .16) for j in plain)
    if free < least:
        raise ValueError('Narration and character lines are %.1f s too long for %d s. Shorten the narration first, then a line.' % (least-free, total))
    fit = lambda k: {j: min(max(pause[j]*k, min(pause[j], .16)), max(max_pause, .16)) for j in plain}
    lo, hi = 0., 50.
    for _ in range(60):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if sum(fit(mid).values()) <= free else (lo, mid)
    gaps = fit(lo)
    spare = free-sum(gaps.values())
    extra = min(1., spare/len(held)) if held else 0.          # reaction time around a line
    spare -= extra*len(held)
    if spare > 1.5:
        raise ValueError('The recording is %.1f s too short for %d s. Add narrator text or a character line, or raise --max-pause.' % (spare, total))
    t, phrases, starts = lead, [], [0]*len(lines)
    for j in range(n+1):
        if j in held:
            t += extra/2+(air if j else 0)
            for k, i in enumerate(held[j]):
                t += between if k else 0
                starts[i] = t
                t += lines[i]['end']-lines[i]['start']
            t += extra/2+(air if j < n else 0)
        elif 0 < j < n:
            t += gaps[j]
        if j < n:
            phrases.append(t)
            t += length[j]
    return phrases, starts, lo


def spread(narration, words, lines, total, db=-46, **opts):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(narration), '-vn', '-ar', str(RATE), '-ac', '2', '-f', 's16le', '-'])
    audio = np.frombuffer(raw, '<i2').reshape(-1, 2)
    spans = detect(audio, db)
    own = owners(words, spans)
    phrases, starts, scale = layout(spans, lines, breaks(lines, words, spans, own), total, **opts)
    out = np.zeros((sample(total), 2), '<i2')
    for (s, e), t in zip(spans, phrases):
        at = sample(t)
        left, right = min(HOP, s, at), max(0, min(HOP, len(audio)-e, len(out)-at-(e-s)))
        piece = audio[s-left:e+right].astype(float)
        if left: piece[:left] *= np.linspace(0, 1, left)[:, None]
        if right: piece[-right:] *= np.linspace(1, 0, right)[:, None]
        out[at-left:at-left+len(piece)] = piece.astype('<i2')
    timed = []
    for w, j in zip(words, own):
        s, e = spans[j]
        timed.append(dict(w, s=round(phrases[j]+(max(s, sample(w['s']))-s)/RATE, 4), e=round(phrases[j]+(min(e, sample(w['e']))-s)/RATE, 4)))
    placed = [dict(c, start=round(t, 2), end=round(t+c['end']-c['start'], 2)) for c, t in zip(lines, starts)]
    return out, timed, placed, scale


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('spec')
    p.add_argument('--narration', required=True)
    p.add_argument('--words', required=True)
    p.add_argument('--out', default='planned')
    p.add_argument('--write', action='store_true', help='store the new times in dialogue_master of the spec')
    p.add_argument('--air', type=float, default=.35, help='silence before and after a character line')
    p.add_argument('--max-pause', type=float, default=1.3, help='longest pause between two narrator phrases')
    a = p.parse_args()
    try:
        spec, folder = load(a.spec), Path(a.out)
        lines = spec.get('dialogue_master') or []
        total = spec['timing']['total_seconds']
        audio, words, placed, scale = spread(a.narration, load(a.words)['words'], lines, total,
                                             spec.get('threshold_db', -46), air=a.air, max_pause=a.max_pause)
        folder.mkdir(parents=True, exist_ok=True)
        with wave.open(str(folder/'narration_timed.wav'), 'wb') as f:
            f.setparams((2, 2, RATE, 0, 'NONE', 'not compressed'))
            f.writeframes(audio.tobytes())
        save(folder/'words_timed.json', {'duration': total, 'words': words})
        save(folder/'dialogue_timed.json', placed)
        if a.write:
            save(a.spec, dict(spec, dialogue_master=placed))
        print('%d words, last at %.2f s of %d, pauses x%.2f' % (len(words), words[-1]['e'], total, scale))
        for c in placed:
            print('  %.2f–%.2f %s: %s' % (c['start'], c['end'], c['speaker'], c['text']))
    except (KeyError, ValueError, TypeError) as e:
        p.error(str(e))
