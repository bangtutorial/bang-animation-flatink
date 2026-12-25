"""Build the production sheet: one self-contained HTML page for the manual hand-off workflow.

    python build_sheet.py spec.json --out sheet.html [--max-side 1600] [--inline-media] [--port 8791]

The sheet replaces a long .md hand-off. It is read-only (tabs, copy buttons, nothing to tick):
  Script · Images · Preview · Videos · Assemble
Tabs whose data is not in the spec yet show a short "opens after ..." note, so the same command is re-run at every stage.

spec.json (paths are relative to the spec file):
{
  "title": "Black Bart",
  "format": "Short 9:16 · English narration",
  "video_title": "He Robbed 28 Stagecoaches And Got Caught By His Laundry",
  "narration_file": "narration.mp3",                      # the name the user sends the audio back under
  "dialogue": [{"clip":1,"speaker":"Black Bart","start":11.2,"end":13.5,"text":"Please throw down the box.","delivery":"polite"}],
  "narration_only": false,                                # true only when the user asked for a film without character lines
  "scenes": [{"tag": "V1 · 0-15 s", "text": "narration ...", "vo_cues": [{"tag":"curious"}], "line": "BLACK BART: “Please throw down the box.”"}],
  "images_dir": "refs",                                   # where the user's generated images are (once they exist)
  "images": [{"id": "G1", "title": "Black Bart sheet", "model": "GPT Image 2.6", "size": "16:9 · 2K",
              "file": "sheet_bart.png", "attach": [], "prompt": "..."}],
  "preview": {"file": "clay/preview.mp4",                 # omit until the block-out exists
              "legend": [{"color": "#D9705F", "label": "Black Bart"}]},
  "video_settings": "Muse Video 2.0, generate, 720p, 9:16, audio on",
  "videos": [{"id": "V1", "title": "The stagecoach is stopped", "seconds": 15, "range": "0:00-0:15",
              "moves": "Drop from above, wheel ride, whip pan ...",
              "clay": "clay/clay_v1_ref.mp4", "attach": ["sheet_bart.png", "sheet_cast.png"],
              "note": "One character line at 11 s ...", "prompt": "...", "out": "video_1.mp4"}]
}
"videos" entries without "prompt" are enough for the Preview tab; the Videos tab opens once every video has a prompt.
Images are embedded (JPEG, longest side --max-side) so a click can copy them to the clipboard even from a file:// page.
Clay clips are linked by relative path; --inline-media embeds them too (bigger file, works anywhere).
A click on a clay clip copies the FILE (through serve_sheet.py), never downloads or opens it: served, the page asks its own
server; opened as a file, it asks the sheet server on --port (default 8791). With no server running the tile says so.
"""
import argparse
import base64
import html
import io
import json
import mimetypes
import os
import sys

ap = argparse.ArgumentParser()
ap.add_argument('spec')
ap.add_argument('--out', default='sheet.html')
ap.add_argument('--max-side', type=int, default=1600)
ap.add_argument('--inline-media', action='store_true')
ap.add_argument('--port', type=int, default=8791, help='port of serve_sheet.py, used when the sheet is opened as a file')
a = ap.parse_args()

base = os.path.dirname(os.path.abspath(a.spec))
spec = json.load(open(a.spec, encoding='utf-8-sig'))
E = lambda s: html.escape(str(s), quote=True)
images = spec.get('images', [])
videos = spec.get('videos', [])
scenes = spec.get('scenes', [])
preview = spec.get('preview')
img_dir = os.path.join(base, spec.get('images_dir', 'refs'))
has_prompts = bool(videos) and all(v.get('prompt') for v in videos)
total = sum(int(v.get('seconds', 0)) for v in videos)
warn = []
timing = spec.get('timing')
timing_info = ''
from plan_clips import check_voices, validate
try:
    warn += filter(None, [check_voices(spec)])
except ValueError as exc:
    if timing:
        ap.error(str(exc))
    warn.append(str(exc))                       # specs written before 1.6 have no timing
if timing:
    try:
        target, requested, cap = validate(spec)
    except (KeyError, ValueError, TypeError) as exc:
        ap.error('Check clip plan: %s' % exc)
    timing_info = ('<div class="timing"><strong>Adaptive</strong><span>%s</span>'
                   '<span>Target %d s</span><span>Max per generation %d s</span>' %
                   (E(timing['model']), target, requested))
    if cap != requested:
        timing_info += '<span>Effective limit %d s</span>' % cap
    if videos:
        label = 'VO aligned' if spec.get('segmentation') == 'locked' else 'Provisional'
        timing_info += '<span>%s · %d clips · %s s</span>' % (
            label, len(videos), ' + '.join(str(v['seconds']) for v in videos))
    else:
        timing_info += '<span>Clip lengths pending VO</span>'
    timing_info += '</div>'


def generation_note(v):
    if not timing: return ''
    length = v.get('generate_seconds', v['seconds'])
    note = v.get('range', '')
    if length != v['seconds']:
        note += ' · Generate %d s, retain the first %d s' % (length, v['seconds'])
    return note



def data_uri_image(path):
    try:
        from PIL import Image
        im = Image.open(path).convert('RGB')
        im.thumbnail((a.max_side, a.max_side), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, 'JPEG', quality=88)
        return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
    except ImportError:
        mime = mimetypes.guess_type(path)[0] or 'image/png'
        return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


def media_src(rel):
    """Relative link, or a data URI with --inline-media. Returns (src, exists)."""
    path = os.path.join(base, rel)
    if not os.path.exists(path):
        warn.append('missing media: ' + rel)
        return rel.replace('\\', '/'), False
    if a.inline_media:
        return 'data:video/mp4;base64,' + base64.b64encode(open(path, 'rb').read()).decode(), True
    return rel_link(rel), True


def rel_link(rel):
    """The file's path relative to the sheet, used by serve_sheet.py to copy it (also when the clip is inlined)."""
    out_dir = os.path.dirname(os.path.abspath(a.out))
    return os.path.relpath(os.path.join(base, rel), out_dir).replace('\\', '/')


IMG = {}
for v in videos:
    for f in v.get('attach', []):
        if f in IMG:
            continue
        p = os.path.join(img_dir, f)
        if os.path.exists(p):
            IMG[f] = data_uri_image(p)
        else:
            warn.append('image not found in %s: %s' % (spec.get('images_dir', 'refs'), f))

# ---------------------------------------------------------------- panels
def cue_text(number, by_scene=False):
    rows = []
    for c in spec.get('dialogue', []):
        if (c.get('scene', c['clip']) if by_scene else c['clip']) == number:
            prefix = 'V%d · ' % c['clip'] if timing and by_scene else ''
            rows.append(prefix + '%.2f–%.2f s · %s · “%s” · %s' % (
                c['start'],c['end'],c['speaker'],c['text'],c.get('delivery','')))
    return ' / '.join(rows)


def draft_lines(number):
    """Lines of dialogue_master under their scene while the clip plan does not exist yet."""
    rows = []
    for c in spec.get('dialogue_master', []):
        n, seen, home = c.get('after_words'), 0, len(scenes)
        for k, s in enumerate(scenes, 1):
            seen += len(s['text'].split())
            if (n <= seen) if type(n) is int else (c.get('start', 0) < s.get('end', 0)):
                home = k
                break
        if c.get('scene', home) == number:
            rows.append(' · '.join(filter(None, [c['speaker'], '“%s”' % c['text'], c.get('delivery', '')])))
    return ' / '.join(rows)


def script_line(s, num):
    return cue_text(num, True) or (not spec.get('dialogue') and draft_lines(num)) or s.get('line')


def narration_v4(scene, number):
    """Insert delivery cues without changing the spoken words or including character lines."""
    text = scene['text']
    if not text.strip():
        return text
    cues = scene.get('vo_cues')
    if cues is None:
        cues = [{'tag': 'curious' if number == 1 and '?' in text else 'calmly'}]
    output, cursor = [], 0
    for cue in cues:
        tag = cue['tag'].strip()
        if not tag or any(ch in tag for ch in '[]\r\n'):
            raise ValueError('Scene %d: use a plain vo_cues tag without brackets' % number)
        before = cue.get('before')
        pos = text.find(before, cursor) if before else (0 if not output else -1)
        if pos < 0:
            raise ValueError('Scene %d: use an exact phrase in narration order for vo_cues.before: %r' % (number, before))
        end = pos + len(before or '')
        output.extend((text[cursor:pos], '[' + tag + '] ', text[pos:end]))
        cursor = end
    return ''.join(output) + text[cursor:]


def panel_script():
    rows = ''.join(
        '<div class="scene"><span class="tag">%s</span><div class="scene-body"><div class="narr" data-v4="%s">%s</div>%s</div></div>' % (
            E(s.get('tag', '')), E(narration_v4(s, num)), E(s['text']),
            '<div class="line">%s</div>' % E(script_line(s, num)) if script_line(s, num) else '')
        for num,s in enumerate(scenes,1))
    narration = '\n\n'.join(s['text'] for s in scenes)
    return '''<h2>Step 1 · Script</h2>
<p class="lead">This is the narration for the whole video, one block per scene. A line in a yellow box is spoken by a character:
the video model voices it, so leave it out of your recording. Record it or run it through a text-to-speech tool, then send
the audio file to the chat as <code>%s</code>.</p>
<div class="card">
<div class="k">Video title</div><div class="vtitle">%s</div>
<div class="vo-format">
<label for="vo-format">Narration format</label>
<select id="vo-format" autocomplete="off">
<option value="standard" selected>Standard</option>
<option value="v4">ElevenLabs v4</option>
</select>
<span class="small soft" id="vo-hint" aria-live="polite">Plain narration without voice tags.</span>
</div>
%s
<button class="btn" data-copy-text="%s">Copy narration</button>
</div>''' % (E(spec.get('narration_file', 'narration.mp3')), E(spec.get('video_title', spec['title'])), rows, E(narration))


def panel_images():
    cards = ''
    for g in images:
        att = ''.join('<span class="chip mark">%s</span>' % E(x) for x in g.get('attach', [])) or '<span>nothing, text only</span>'
        cards += '''<article class="card img-card">
<div class="card-head"><span class="chip">%s</span><h3>%s</h3></div>
<div class="meta"><div><span class="k">Model </span>%s</div><div><span class="k">Size </span>%s</div>
<div><span class="k">Save as </span><code>%s</code></div><div class="attach"><span class="k">Attach</span>%s</div></div>
<pre tabindex="0">%s</pre>
<button class="btn" data-copy-prev>Copy prompt</button>
</article>''' % (E(g['id']), E(g['title']), E(g.get('model', '')), E(g.get('size', '')), E(g['file']), att, E(g['prompt']))
    return '''<div class="row-head"><h2>Step 2 · Images</h2><span class="count">%d images</span></div>
<p class="lead">Copy a prompt, paste it into your image tool and save the result under the file name shown. Attach another
image only when the card asks for it. When all are done, send them to the chat.</p>
<div class="grid">%s</div>''' % (len(images), cards)


def locked(step, title, text):
    return '<h2>Step %d · %s</h2><div class="card locked"><p>%s</p></div>' % (step, title, text)


def panel_preview():
    if not preview:
        return locked(3, 'Preview', 'This step opens after you send your narration and the images to the chat. The block-out '
                      'preview is built on the timing of your narration.')
    src, _ = media_src(preview['file'])
    legend = ''.join('<span class="leg"><i style="background:%s"></i>%s</span>' % (E(x['color']), E(x['label']))
                     for x in preview.get('legend', []))
    rows = ''
    for num,v in enumerate(videos,1):
        csrc, ok = media_src(v['clay']) if v.get('clay') else ('', False)
        thumb = '<video class="clip-thumb" muted playsinline preload="metadata" src="%s#t=1"></video>' % E(csrc) if ok and not a.inline_media \
            else ('<video class="clip-thumb" muted playsinline preload="metadata" src="%s"></video>' % E(csrc) if ok else '<span class="clip-thumb"></span>')
        rows += '''<div class="clip">%s<div class="clip-body"><div class="clip-head"><span class="chip">%s</span>
<span class="clip-title">%s</span><span class="tag">%s</span></div><div class="moves">%s</div></div></div>''' % (
            thumb, E(v['id']), E(v['title']), E(v.get('range', '%s s' % v.get('seconds', ''))), E(' · '.join(filter(None,[v.get('moves',''), cue_text(num)]))))
    return '''<div class="row-head"><h2>Step 3 · Preview</h2><span class="count">%d clips · %d s</span></div>
<p class="lead">Watch the block-out before any video is generated. It fixes the camera, the cuts and the timing of every
clip, played with your narration. The grey world and the coloured figures are only markers; the look comes from your images.</p>
<div class="preview">
<div class="player"><video controls playsinline preload="metadata" src="%s"></video>
<div class="small"><code>%s</code> · all clips with your narration</div><div class="legend">%s</div></div>
<div class="checks"><h3>Check each clip</h3>
<p class="small soft">Does each shot land on the right words? Is the camera move the one you want? Is everyone in the shot
who should be? A change here costs nothing; a change after the videos are generated costs a new generation.</p>
%s
<div class="dark"><p>When every clip looks right, tell the chat <code>Preview approved</code> and the Videos step opens.</p>
<p class="small">To change something, name the clip and the second, for example: “V3, start the chase one second later”.
You get a new preview to check.</p></div>
</div></div>''' % (len(videos), total, E(src), E(os.path.basename(preview['file'])), legend, rows)


def panel_videos():
    if not has_prompts:
        return locked(4, 'Videos', 'This step opens after you approve the preview.')
    bar = ''.join('<div style="flex:%d 1 0">%s · %d s</div>' % (int(v['seconds']), E(v['id']), int(v['seconds'])) for v in videos)
    cards = ''
    for num,v in enumerate(videos,1):
        csrc, ok = media_src(v['clay'])
        cname = os.path.basename(v['clay'])
        tiles = '''<button class="tile" draggable="true" data-copy-file="%s" data-path="%s" data-name="%s"><span class="thumb"><video muted loop playsinline preload="metadata" src="%s"></video>
<b>VIDEO</b></span><span class="slot">Video reference</span><code>%s</code><span class="act">Click to copy</span></button>''' % (
            E(csrc), E(rel_link(v['clay'])), E(cname), E(csrc if a.inline_media else csrc + '#t=1'), E(cname))
        for k, f in enumerate(v.get('attach', [])):
            if f in IMG:
                tiles += '''<button class="tile" data-copy-img="%s"><span class="thumb"><img data-img="%s" alt="%s"></span>
<span class="slot">Image %d</span><code>%s</code><span class="act">Click to copy</span></button>''' % (E(f), E(f), E(f), k + 1, E(f))
            else:
                tiles += '''<div class="tile"><span class="thumb missing"></span><span class="slot">Image %d</span><code>%s</code>
<span class="act">your file</span></div>''' % (k + 1, E(f))
        cards += '''<article class="card vid-card">
<div class="card-head"><span class="chip">%s</span><h3>%s</h3><span class="secs"><b>%d</b> seconds</span></div>
<div class="tiles">%s</div>
%s
<pre tabindex="0">%s</pre>
<div class="actions"><button class="btn" data-copy-prev>Copy prompt</button>
<span class="small"><span class="k">Save the result as </span><code>%s</code></span></div>
</article>''' % (E(v['id']), E(v['title']), int(v.get('generate_seconds',v['seconds'])), tiles,
                 '<p class="small soft">%s</p>' % E(' · '.join(filter(None,[generation_note(v),v.get('note'), 'Native audio ON · '+cue_text(num) if cue_text(num) else '']))) if generation_note(v) or v.get('note') or cue_text(num) else '', E(v['prompt']), E(v.get('out', '')))
    return '''<div class="row-head"><h2>Step 4 · Videos</h2><span class="count">%d clips</span></div>
<p class="lead">Generate %d clips with the same settings: %s. Attach the references in the order shown, because the prompt
calls the images by number. Click a reference to copy it, then paste it into your video tool with Ctrl+V. You can also
drag the clip.%s</p>
<div class="bar">%s</div>%s''' % (len(videos), len(videos), E(spec.get('video_settings', '')),
        ' <b>Keep native audio on: the characters speak in these clips.</b>' if spec.get('dialogue') else '', bar, cards)


def panel_send():
    if not has_prompts:
        return locked(5, 'Assemble', 'This step opens with the Videos step.')
    files = ''.join('<li>%s</li>' % E(v.get('out', '')) for v in videos)
    return '''<div class="dark send"><div><h2>Step 5 · Assemble</h2>
<p>Send the %d clips to the chat under these file names. The AI joins them in order, lays your narration on top, adds the
captions and sends back the finished video.</p></div><ul>%s</ul></div>''' % (len(videos), files)


tabs = [('script', 'Script', 'Narration', True), ('images', 'Images', '%d prompts' % len(images), True),
        ('preview', 'Preview', 'Block-out' if preview else 'Not ready yet', bool(preview)),
        ('videos', 'Videos', '%d clips' % len(videos) if has_prompts else 'Not ready yet', has_prompts),
        ('send', 'Assemble', 'Done by the AI' if has_prompts else 'Not ready yet', has_prompts)]
panels = {'script': panel_script(), 'images': panel_images(), 'preview': panel_preview(), 'videos': panel_videos(),
          'send': panel_send()}
first = 'videos' if has_prompts else 'preview' if preview else 'script'
tab_html = ''.join('<button class="tab%s" role="tab" id="tab-%s" data-tab="%s" aria-selected="false" aria-controls="panel-%s">'
                   '<span class="n">%d</span><span><span class="t">%s</span><span class="sub">%s</span></span></button>' % (
                       '' if ready else ' locked', k, k, k, i + 1, t, E(sub)) for i, (k, t, sub, ready) in enumerate(tabs))
panel_html = ''.join('<section class="panel" role="tabpanel" id="panel-%s" aria-labelledby="tab-%s" hidden>%s</section>' % (k, k, panels[k])
                     for k, _, _, _ in tabs)
stats = ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % (n, l) for n, l in (
    (len(images), 'images'), (len(videos) or '–', 'videos'), (total or '–', 'seconds')))

CSS = '''
:root{--bg:#F4F5F7;--card:#FFFFFF;--ink:#16181D;--mute:#5B6270;--soft:#3D4350;--line:#DFE2E8;--mark:#FFE9A6;--dark2:#2A2E37;
--mono:"JetBrains Mono",ui-monospace,Consolas,monospace;--head:"Space Grotesk",Inter,system-ui,sans-serif}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
.page{max-width:1120px;margin:0 auto;padding:40px 24px 72px;display:flex;flex-direction:column;gap:32px}
h1,h2,h3{font-family:var(--head);margin:0}
h1{font-size:44px;line-height:1.05;letter-spacing:-.02em}
h2{font-size:28px}h3{font-size:19px;min-width:0}
p{margin:0}
code,pre,.tag,.chip,.count,.bar,.eyebrow{font-family:var(--mono)}
code{font-size:.9em;overflow-wrap:anywhere}
.head{display:flex;flex-wrap:wrap;gap:24px;align-items:flex-end;justify-content:space-between}
.eyebrow{font-size:13px;font-weight:500;letter-spacing:.08em;color:var(--mute);margin-bottom:10px}
.fmt{color:var(--mute);margin-top:10px}
.timing{display:flex;align-items:center;flex-wrap:wrap;gap:8px 20px;font-size:14px;color:var(--soft);padding:12px 16px;border:1px solid var(--line);border-radius:12px;background:var(--card)}
.timing strong{color:var(--ink)}
.stats{display:flex;gap:12px;flex-wrap:wrap}
.stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 18px;min-width:96px}
.stat b{display:block;font:700 26px var(--head)}.stat span{font-size:13px;color:var(--mute)}
.tabs{display:flex;flex-wrap:wrap;gap:8px}
.tab{flex:1 1 140px;min-height:60px;display:flex;gap:10px;align-items:center;text-align:left;font:inherit;cursor:pointer;
background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:10px 14px}
.tab .n{flex:0 0 28px;height:28px;border-radius:50%;background:var(--bg);color:var(--ink);display:flex;align-items:center;
justify-content:center;font:700 14px var(--head)}
.tab .t{display:block;font-weight:600;font-size:15px}.tab .sub{display:block;font-size:13px;color:var(--mute)}
.tab[aria-selected=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.tab[aria-selected=true] .n{background:var(--mark)}.tab[aria-selected=true] .sub{color:#D5D9E0}
.tab:focus-visible,.btn:focus-visible,.tile:focus-visible,pre:focus-visible{outline:3px solid #2B6DE5;outline-offset:2px}
.panel{display:flex;flex-direction:column;gap:16px}.panel[hidden]{display:none}
.row-head{display:flex;flex-wrap:wrap;gap:8px 24px;align-items:baseline;justify-content:space-between}
.count{font-size:14px;font-weight:500;color:var(--mute)}
.lead{color:var(--soft);max-width:760px}
.small{font-size:14px}.soft{color:var(--soft)}.k{color:var(--mute);font-size:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;display:flex;flex-direction:column;gap:14px}
.card.locked{color:var(--soft)}
.card-head{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center}
.chip{font-size:13px;font-weight:500;background:var(--ink);color:#fff;border-radius:6px;padding:4px 8px}
.chip.mark{background:var(--mark);color:var(--ink)}
.vtitle{font:700 22px/1.25 var(--head)}
.scene{display:flex;flex-wrap:wrap;gap:8px 16px;border-top:1px solid var(--line);padding-top:14px}
.tag{font-size:13px;font-weight:500;color:var(--mute)}.scene .tag{flex:0 0 104px;padding-top:3px}
.scene-body{flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:8px}
.vo-format{display:flex;align-items:center;gap:10px 14px;flex-wrap:wrap}
.vo-format label{font-weight:600;font-size:15px}
.vo-format select{font:inherit;font-size:15px;border:1px solid var(--line);border-radius:9px;background:var(--bg);color:var(--ink);padding:9px 14px;cursor:pointer}
.vo-format select:focus-visible{outline:2px solid #3366ae;outline-offset:2px}
.vo-format .small{flex:1 1 220px}
.narr{white-space:pre-wrap;overflow-wrap:anywhere}
.narr{font-size:17px;line-height:1.55}
.line{align-self:flex-start;background:var(--mark);border-radius:8px;padding:6px 10px;font-size:15px}
.btn{align-self:flex-start;min-height:44px;padding:0 18px;border-radius:10px;border:1px solid var(--ink);background:var(--ink);
color:#fff;font:600 15px Inter,system-ui,sans-serif;cursor:pointer}
.btn.done{background:var(--card);color:var(--ink)}
.grid{display:flex;flex-wrap:wrap;gap:16px}.img-card{flex:1 1 460px;min-width:0}
.meta{display:flex;flex-direction:column;gap:6px;font-size:14px}
.attach{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
pre{margin:0;max-height:180px;overflow:auto;white-space:pre-wrap;overflow-wrap:anywhere;font-size:13px;line-height:1.55;
background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.preview{display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start}
.player{flex:0 1 300px;min-width:240px;display:flex;flex-direction:column;gap:12px}
.player video{width:100%;aspect-ratio:9/16;border-radius:14px;background:var(--ink);display:block}
.legend{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px}
.leg{display:flex;align-items:center;gap:6px}.leg i{width:12px;height:12px;border-radius:3px}
.checks{flex:1 1 520px;min-width:0;display:flex;flex-direction:column;gap:12px}
.clip{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;display:flex;gap:14px;align-items:center}
.clip-thumb{flex:0 0 56px;width:56px;height:100px;object-fit:cover;border-radius:8px;background:var(--ink)}
.clip-body{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:4px}
.clip-head{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center}
.clip-title{font:700 17px var(--head)}.moves{font-size:14px;line-height:1.45;color:var(--soft)}
.dark{background:var(--ink);color:#fff;border-radius:14px;padding:20px 22px;display:flex;flex-direction:column;gap:10px}
.dark code{background:var(--dark2);border-radius:6px;padding:3px 8px}.dark .small{color:#D5D9E0}
.bar{display:flex;flex-wrap:wrap;gap:4px;min-height:48px;font-size:clamp(10px,2.9vw,14px);font-weight:500}
.bar div{min-height:44px;min-width:84px;overflow:hidden;white-space:nowrap;background:var(--ink);color:#fff;border-radius:8px;display:flex;
align-items:center;justify-content:center}.bar div:nth-child(even){background:var(--soft)}
.secs{margin-left:auto;color:var(--mute);font-size:15px}.secs b{font:700 30px/1 var(--head);color:var(--ink)}
.tiles{display:flex;flex-wrap:wrap;gap:10px}
.tile{width:128px;display:flex;flex-direction:column;gap:6px;padding:8px;border:1px solid var(--line);border-radius:10px;
background:var(--card);color:var(--ink);text-align:left;text-decoration:none;font:inherit;cursor:pointer}
div.tile{cursor:default}.tile.ok{border-color:#1F7A4D}
.thumb{position:relative;display:block;width:110px;height:110px;border-radius:6px;overflow:hidden;background:var(--bg)}
.thumb img,.thumb video{width:100%;height:100%;object-fit:cover;display:block}
.thumb b{position:absolute;left:6px;top:6px;background:var(--ink);color:#fff;border-radius:4px;padding:2px 6px;
font:500 11px var(--mono)}
.slot{font-size:13px;color:var(--mute)}.tile code{font-size:12px;font-weight:500}.act{font-size:13px;font-weight:600}
a.tile .act{text-decoration:underline}
.actions{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center}
.send{flex-direction:row;flex-wrap:wrap;gap:20px 40px;align-items:center;padding:28px}
.send>div{flex:1 1 380px;min-width:0;display:flex;flex-direction:column;gap:10px}.send p{color:#D5D9E0}
.send ul{flex:1 1 260px;margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px;
font:500 14px var(--mono)}.send li{background:var(--dark2);border-radius:8px;padding:8px 12px}
@media (max-width:560px){.page{padding:24px 16px 56px;gap:24px}h1{font-size:34px}h2{font-size:24px}.card{padding:16px}
.tile{width:calc(50% - 5px)}.thumb{width:100%;height:auto;aspect-ratio:1}}
'''

JS = '''
const IMG = %s;
document.querySelectorAll('img[data-img]').forEach(function (i) { i.src = IMG[i.dataset.img]; });
const tabs = Array.from(document.querySelectorAll('.tab'));
function show(k) {
  tabs.forEach(function (t) { t.setAttribute('aria-selected', String(t.dataset.tab === k)); });
  document.querySelectorAll('.panel').forEach(function (p) { p.hidden = p.id !== 'panel-' + k; });
  document.querySelectorAll('.panel video').forEach(function (v) { if (v.closest('.panel').hidden) v.pause(); });
  history.replaceState(null, '', '#' + k);
}
tabs.forEach(function (t) { t.addEventListener('click', function () { show(t.dataset.tab); }); });
const want = location.hash.slice(1);
show(tabs.some(function (t) { return t.dataset.tab === want; }) ? want : %s);
const PORT = %d;
let HELPER = false;      // true when the page is served by serve_sheet.py, which can put a FILE on the clipboard
fetch('/__sheet/ping').then(function (r) { return r.ok ? r.json() : null; })
  .then(function (j) { HELPER = !!(j && j.copy_file); }).catch(function () {});
document.querySelectorAll('[data-copy-file]').forEach(function (t) {
  t.addEventListener('dragstart', function (ev) {
    const url = new URL(t.dataset.copyFile, location.href).href;
    if (url.indexOf('http') === 0) ev.dataTransfer.setData('DownloadURL', 'video/mp4:' + t.dataset.name + ':' + url);
    ev.dataTransfer.setData('text/uri-list', url);
  });
});
function flash(el, text) { const old = el.dataset.label || el.textContent; el.dataset.label = old; el.textContent = text;
  clearTimeout(el._t); el._t = setTimeout(function () { el.textContent = old; }, 1800); }
const voFormat = document.getElementById('vo-format');
const voButton = voFormat.closest('.card').querySelector('[data-copy-text]');
const voRows = Array.from(voFormat.closest('.card').querySelectorAll('.narr'));
const plainVO = voRows.map(row => row.textContent);
function updateVO() {
  const tagged = voFormat.value === 'v4';
  voRows.forEach((row, i) => { row.textContent = tagged ? row.dataset.v4 : plainVO[i]; });
  voButton.dataset.copyText = voRows.map(row => row.textContent).join(String.fromCharCode(10, 10));
  document.getElementById('vo-hint').textContent = tagged
    ? 'Copy narration includes the [voice tags] shown below.'
    : 'Plain narration without voice tags.';
  clearTimeout(voButton._t);
  voButton.textContent = 'Copy narration';
}
voFormat.value = 'standard';
voFormat.addEventListener('change', updateVO);
updateVO();
async function copyText(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch (e) {
    const ta = document.createElement('textarea'); ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (e2) {}
    ta.remove(); return ok; }
}
document.addEventListener('click', async function (ev) {
  const b = ev.target.closest('[data-copy-text],[data-copy-prev],[data-copy-img],[data-copy-file]');
  if (!b) return;
  if (b.dataset.copyFile !== undefined) {
    const act = b.querySelector('.act'), src = b.dataset.copyFile;
    const rel = b.dataset.path || (src.indexOf('data:') !== 0 ? src : '');
    let ok = false;
    if (rel) {
      try {          // served page: same-origin call; page opened as a file: call the local sheet server directly
        const r = HELPER
          ? await fetch('/__sheet/copy-file', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Sheet': '1' },
              body: JSON.stringify({ path: new URL(rel, location.href).pathname }) })
          : await fetch('http://127.0.0.1:' + PORT + '/__sheet/copy-file', { method: 'POST',
              headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify({ path: rel }) });
        ok = !!(await r.json()).ok;
      } catch (e) {}
    }
    flash(act, ok ? 'Copied, now paste' : 'Not copied');
    return;
  }
  if (b.dataset.copyImg) {
    const act = b.querySelector('.act');
    try {
      const img = new Image(); img.src = IMG[b.dataset.copyImg]; await img.decode();
      const c = document.createElement('canvas'); c.width = img.naturalWidth; c.height = img.naturalHeight;
      c.getContext('2d').drawImage(img, 0, 0);
      const blob = await new Promise(function (r) { c.toBlob(r, 'image/png'); });
      await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]);
      flash(act, 'Copied');
    } catch (e) { flash(act, 'Right-click, Copy image'); }
    return;
  }
  const text = b.dataset.copyText !== undefined ? b.dataset.copyText : b.closest('.card').querySelector('pre').textContent;
  flash(b, (await copyText(text)) ? 'Copied' : 'Select the text and copy');
});
document.querySelectorAll('.tile video, .clip-thumb').forEach(function (v) {
  const host = v.closest('.tile') || v;
  host.addEventListener('mouseenter', function () { v.play().catch(function () {}); });
  host.addEventListener('mouseleave', function () { v.pause(); });
});
''' % (json.dumps(IMG), json.dumps(first), a.port)

page = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s · production sheet</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@500;700&display=swap">
<style>%s</style>
</head>
<body>
<div class="page">
<header class="head"><div><div class="eyebrow">PRODUCTION SHEET</div><h1>%s</h1><div class="fmt">%s</div></div>
<div class="stats">%s</div></header>
%s
<nav class="tabs" role="tablist" aria-label="Steps">%s</nav>
%s
</div>
<script>%s</script>
</body>
</html>
''' % (E(spec['title']), CSS, E(spec['title']), E(spec.get('format', '')), stats, timing_info, tab_html, panel_html, JS)

open(a.out, 'w', encoding='utf-8').write(page)
for w in warn:
    print('WARNING:', w, file=sys.stderr)
print('wrote %s (%.1f MB), opens on tab: %s, %d embedded images' % (a.out, os.path.getsize(a.out) / 1e6, first, len(IMG)))
