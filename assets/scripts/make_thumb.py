"""Poster-style 9:16 thumbnail: close-up art (no text) + two lines of text BEHIND the character.
Layers: art -> text shadow/glow -> text -> character cutout (background-removed copy of the art).
python make_thumb.py art.png cutout.png "HE SAID" "PLEASE." out.png [overlap=0.22] [big_colour_hex=FFC531] [big_width=0.90]
overlap = share of the big letters' cap height hidden behind the character's head (0 = just touching, 0.22 = 22 %).
big_width = width of the big line as a fraction of the image width. Also saves a 1080 x 1920 copy as <out stem>_1080.jpg."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
art, cut, small, big, out = sys.argv[1:6]
overlap = float(sys.argv[6]) if len(sys.argv) > 6 else 0.22
col_big = sys.argv[7] if len(sys.argv) > 7 else 'FFC531'
big_w = float(sys.argv[8]) if len(sys.argv) > 8 else 0.90
F = 'C:/Windows/Fonts/Montserrat-Black.ttf'
im = Image.open(art).convert('RGBA'); W, H = im.size
fg = Image.open(cut).convert('RGBA').resize((W, H), Image.LANCZOS)
ma = fg.split()[3]
# top of the character's head, searched in the middle 40 % of the image
px = ma.load(); top = H
for x in range(int(W * 0.30), int(W * 0.70), 4):
    for y in range(0, H, 2):
        if px[x, y] > 128:
            top = min(top, y); break
def width(text, f, size, sp): return sum(f.getlength(c) for c in text) + sp * size * (len(text) - 1)
def fit(text, target_w, sp=0):
    size = 40
    while True:
        f = ImageFont.truetype(F, size)
        if width(text, f, size, sp) >= target_w: return f, size
        size += 2
def draw_line(layer, text, f, size, y, fill, sp=0):
    d = ImageDraw.Draw(layer); x = (W - width(text, f, size, sp)) / 2
    for c in text:
        d.text((x, y), c, font=f, fill=fill); x += f.getlength(c) + sp * size
fb, sb = fit(big, W * big_w); fs, ss = fit(small, W * 0.48, 0.06)
bb = fb.getbbox('H'); cap_b = bb[3] - bb[1]; bs = fs.getbbox('H'); cap_s = bs[3] - bs[1]
big_bottom = top + int(cap_b * overlap)
y_big = big_bottom - bb[3]
y_small = (big_bottom - cap_b) - int(ss * 0.16) - cap_s - bs[1]
hexrgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
txt = Image.new('RGBA', im.size, (0, 0, 0, 0))
draw_line(txt, small, fs, ss, y_small, (255, 244, 220, 255), 0.06)
draw_line(txt, big, fb, sb, y_big, hexrgb(col_big) + (255,))
grad = Image.new('RGBA', im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(grad)
t0, t1 = big_bottom - cap_b, big_bottom
for y in range(t0, t1):
    gd.line([(0, y), (W, y)], fill=(255, 255, 255, int(80 * (1 - (y - t0) / max(1, t1 - t0)))))
mask_big = Image.new('L', im.size, 0); draw_line(mask_big, big, fb, sb, y_big, 255)
txt = Image.alpha_composite(txt, Image.composite(grad, Image.new('RGBA', im.size, (0, 0, 0, 0)), mask_big))
alpha = txt.split()[3]
shadow = Image.new('RGBA', im.size, (18, 8, 30, 0)); shadow.putalpha(alpha.filter(ImageFilter.GaussianBlur(20)).point(lambda v: min(255, int(v * 0.95))))
shadow = shadow.transform(im.size, Image.AFFINE, (1, 0, 0, 0, 1, -16))
dark = Image.new('RGBA', im.size, (10, 6, 28, 0)); dark.putalpha(alpha.filter(ImageFilter.GaussianBlur(70)).point(lambda v: int(v * 0.45)))
res = Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(im, dark), shadow), txt)
res = Image.alpha_composite(res, fg)          # character in front of the text
res.convert('RGB').save(out, quality=95)
res.convert('RGB').resize((1080, 1920), Image.LANCZOS).save(out.rsplit('.', 1)[0] + '_1080.jpg', quality=92)
print('ok', out, 'head top y=%d (%.0f%%)' % (top, 100 * top / H), 'font', sb, ss)
