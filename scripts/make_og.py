# Builds the 1200x630 share card (og-card.jpg) from the hero image. Run: python3 scripts/make_og.py og-card.jpg
# Needs Pillow, Crimson Text and Inter fonts installed.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
import os
SRC = os.path.join(os.path.dirname(__file__), '..', 'assets', 'hero.webp')
OUT = sys.argv[1] if len(sys.argv) > 1 else 'og-card.jpg'
W, H = 1200, 630
SER = '/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Regular.ttf'
def inter(w, size):
    return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', size)

src = Image.open(SRC).convert('RGB')
# crop: keep peak + rider, shift so peak sits right of centre
cx0, cy0 = 150, 120
crop_w = 1386; crop_h = int(crop_w * H / W)
base = src.crop((cx0, cy0, cx0 + crop_w, cy0 + crop_h)).resize((W, H), Image.LANCZOS).convert('RGBA')
s = W / crop_w
def P(x, y): return ((x - cx0) * s, (y - cy0) * s)

# darkening: left side and bottom-left, keep right scene bright
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for x in range(W):
    a = int(max(0, 215 * (1 - x / (W * 0.66))))
    d.line([(x, 0), (x, H)], fill=(9, 22, 20, a))
base = Image.alpha_composite(base, ov)
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(H):
    a = int(max(0, 150 * (y / H - 0.45) / 0.55))
    d.line([(0, y), (W * 0.62, y)], fill=(9, 22, 20, a))
base = Image.alpha_composite(base, ov.filter(ImageFilter.GaussianBlur(40)))

# ridge line with glow and labelled nodes
pts = [(150,527),(240,520),(320,512),(400,490),(480,486),(565,462),(640,457),(720,442),(800,422),(870,405),(935,388),(1000,404),(1080,431),(1160,440),(1195,435),(1250,446),(1300,452)]
R = [P(*p) for p in pts if P(*p)[0] > 470]
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
gd.line(R, fill=(255, 196, 90, 210), width=10, joint='curve')
base = Image.alpha_composite(base, glow.filter(ImageFilter.GaussianBlur(7)))
d = ImageDraw.Draw(base)
d.line(R, fill=(255, 214, 130, 255), width=3, joint='curve')
lab = inter('SemiBold', 17)
nodes = [((935,388),'Semantic model',-1), ((1195,435),'AI agents & LLMs',-1)]
for (x, y), t, side in nodes:
    px, py = P(x, y)
    tw = d.textlength(t, font=lab); w = tw + 26; h = 32
    ly = py - 56 if side < 0 else py + 22
    bx = min(max(px - w / 2, 500), W - w - 14)
    d.line([(px, py), (px, ly + (h if side < 0 else 0))], fill=(255, 210, 122, 170), width=2)
    d.rounded_rectangle((bx, ly, bx + w, ly + h), radius=16, fill=(14, 30, 34, 215), outline=(255, 210, 122, 150), width=1)
    d.text((bx + 13, ly + 6), t, font=lab, fill=(255, 255, 255))
    d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=(255, 255, 255), outline=(227, 169, 43), width=3)

# headline block
d.text((56, 40), 'Robert Engstrom', font=ImageFont.truetype(SER, 74), fill=(255, 255, 255))
d.text((59, 132), 'Data, analytics & AI engineer', font=inter('SemiBold', 29), fill=(255, 214, 130))
d.text((59, 174), 'Power BI  ·  Microsoft Fabric  ·  Snowflake', font=inter('Medium', 21), fill=(232, 239, 235))

# dashboard card (frosted)
card = (56, 238, 476, 580)
blur = base.crop(card).filter(ImageFilter.GaussianBlur(14))
base.paste(blur, card[:2])
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.rounded_rectangle(card, radius=18, fill=(12, 28, 25, 200), outline=(255, 255, 255, 60), width=1)
base = Image.alpha_composite(base, ov); d = ImageDraw.Draw(base)
x0, y0 = card[0] + 20, card[1] + 18
d.text((x0, y0), 'Sales overview', font=inter('SemiBold', 18), fill=(255, 255, 255))
d.text((x0 + 300, y0 + 2), 'Q3', font=inter('Medium', 15), fill=(169, 189, 180))
# KPI tiles
kpis = [('Revenue', '$2.41M', '+12.4%'), ('Margin', '38.2%', '+1.6 pts'), ('Orders', '18,930', '+8.1%')]
for i, (k, v, c) in enumerate(kpis):
    tx = x0 + i * 128; ty = y0 + 34
    d.rounded_rectangle((tx, ty, tx + 118, ty + 76), radius=10, fill=(29, 59, 51))
    d.text((tx + 10, ty + 8), k, font=inter('Medium', 13), fill=(169, 189, 180))
    d.text((tx + 10, ty + 26), v, font=inter('Bold', 22), fill=(255, 255, 255))
    d.text((tx + 10, ty + 54), c, font=inter('SemiBold', 12), fill=(126, 214, 160))
# bar chart by region + trend line
cy = y0 + 128
d.text((x0, cy), 'Revenue growth by region', font=inter('Medium', 13), fill=(169, 189, 180))
bars = [('Mountain W', 14.2), ('Southeast', 9.8), ('Northeast', 6.1), ('Midwest', 3.4), ('Pacific', -1.7)]
for i, (n, v) in enumerate(bars):
    by = cy + 24 + i * 30
    d.text((x0, by - 1), n, font=inter('Medium', 13), fill=(214, 226, 220))
    bw = abs(v) / 14.2 * 200
    col = (227, 169, 43) if i == 0 else ((201, 106, 74) if v < 0 else (124, 196, 173))
    d.rounded_rectangle((x0 + 96, by + 2, x0 + 96 + max(bw, 6), by + 14), radius=6, fill=col)
    d.text((x0 + 96 + max(bw, 6) + 8, by - 1), f'{v:+.1f}%', font=inter('SemiBold', 13), fill=(255, 255, 255))

# AI question / answer bubbles, overlapping the card's right edge
qf, af = inter('Medium', 16), inter('SemiBold', 16)
q = 'Which region grew fastest last quarter?'
a1 = 'Mountain West, up 14.2%. I wrote the'
a2 = 'DAX against the semantic model.'
def bubble(x, y, lines, font, fill, txt, icon=False):
    tw = max(d.textlength(l, font=font) for l in lines)
    w = tw + 30 + (28 if icon else 0); h = 16 + 24 * len(lines)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle((x + 2, y + 6, x + w + 2, y + h + 6), radius=16, fill=(0, 0, 0, 90))
    return (x, y, w, h, lines, font, fill, txt, icon, sh.filter(ImageFilter.GaussianBlur(8)))
b1 = bubble(470, 300, [q], qf, (255, 255, 255), (22, 32, 28))
b2 = bubble(520, 368, [a1, a2], af, (14, 30, 34), (255, 255, 255), icon=True)
for b in (b1, b2):
    base = Image.alpha_composite(base, b[-1])
d = ImageDraw.Draw(base)
for (x, y, w, h, lines, font, fill, txt, icon, _) in (b1, b2):
    d.rounded_rectangle((x, y, x + w, y + h), radius=16, fill=fill, outline=(255, 210, 122) if icon else None, width=2 if icon else 0)
    tx = x + 15
    if icon:
        cxs, cys = x + 22, y + 22
        d.polygon([(cxs, cys - 9), (cxs + 3, cys - 3), (cxs + 9, cys), (cxs + 3, cys + 3), (cxs, cys + 9), (cxs - 3, cys + 3), (cxs - 9, cys), (cxs - 3, cys - 3)], fill=(255, 210, 122))
        tx += 28
    for i, l in enumerate(lines):
        d.text((tx, y + 9 + 24 * i), l, font=font, fill=txt)

d.text((59, H - 38), 'robertjengstrom.com', font=inter('Medium', 19), fill=(255, 255, 255))
base.convert('RGB').save(OUT, quality=88, optimize=True)
print('saved', OUT)
