#!/usr/bin/env python3
"""og.png 1200x630 — Twiggy's Fish and Chips (2x supersample).
Bill-posted enamel identity: cream newsprint ground, red enamel panel,
candy-stripe chip-paper band, Impact-class wordmark. Shop identity only."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 630
S = 2
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "og.png")

PAPER = (247, 241, 225); PAPER2 = (236, 226, 203)
INK = (28, 26, 23); INK2 = (87, 80, 63)
RED = (194, 35, 38); CREAM = (249, 244, 230); BRASS = (184, 137, 43)

def font(paths, size):
    bases = ["/System/Library/Fonts/Supplemental/", "/System/Library/Fonts/"]
    for b in bases:
        for n in paths:
            p = b + n
            if os.path.exists(p):
                try: return ImageFont.truetype(p, size)
                except Exception: pass
    return ImageFont.load_default()

impact = lambda s: font(["Impact.ttf", "Helvetica-Bold.ttf"], s * S)
serif  = lambda s: font(["Georgia Bold.ttf", "Times New Roman Bold.ttf"], s * S)
serifm = lambda s: font(["Georgia.ttf", "Times New Roman.ttf"], s * S)

img = Image.new("RGB", (W * S, H * S), PAPER)
d = ImageDraw.Draw(img, "RGBA")
def P(x, y): return (x * S, y * S)

# faint newsprint texture: thin horizontal lines
for y in range(0, H * S, 8):
    d.line([(0, y), (W * S, y)], fill=(238, 231, 212), width=2)

# enamel double border around the whole card
d.rectangle([P(10, 10), P(W - 10, H - 10)], outline=INK, width=5 * S)
d.rectangle([P(20, 20), P(W - 20, H - 20)], outline=RED, width=3 * S)

# left vertical candy-stripe band (chip paper)
bx0, bx1 = 44, 74
y = 44
i = 0
while y < H - 44:
    col = RED if i % 2 == 0 else CREAM
    d.rectangle([P(bx0, y), P(bx1, min(y + 26, H - 44))], fill=col)
    y += 26; i += 1
d.rectangle([P(bx0, 44), P(bx1, H - 44)], outline=INK, width=2 * S)

L = 110  # left content edge

# kicker
d.text((P(L, 74)), "A PROPER BRITISH CHIP SHOP · SPOKANE, WA", font=serif(19), fill=INK2)

# wordmark: TWIGGY'S in enamel red, FISH AND CHIPS in ink
d.text((P(L, 118)), "TWIGGY’S", font=impact(112), fill=RED)
d.text((P(L, 258)), "FISH AND CHIPS", font=impact(74), fill=INK)

# brass rule
d.rectangle([P(L, 366), P(L + 300, 371)], fill=BRASS)

# enamel plate panel bottom-left: address + hours
px0, py0, px1, py1 = L, 400, 760, 560
d.rounded_rectangle([P(px0, py0), P(px1, py1)], radius=14 * S, fill=RED, outline=INK, width=3 * S)
d.rounded_rectangle([P(px0 + 8, py0 + 8), P(px1 - 8, py1 - 8)], radius=10 * S, outline=CREAM, width=2 * S)
d.text((P(px0 + 26, py0 + 24)), "1505 N ASH ST · SPOKANE WA 99201", font=serif(21), fill=CREAM)
d.text((P(px0 + 26, py0 + 62)), "TUE–SAT 11:30–3 & 4:30–8", font=impact(30), fill=CREAM)
d.text((P(px0 + 26, py0 + 108)), "(509) 263-7790", font=serif(21), fill=(243, 224, 212))

# right column: fish + chips mark drawn big (reuse favicon geometry scaled)
def fish(cx, cy, sc):
    def pt(x, y): return ((x - 26) * sc + cx, (y - 26) * sc + cy)
    body = [pt(12,27), (pt(17,19)[0], pt(17,19)[1]), (pt(27,17)[0], pt(27,17)[1]),
            (pt(34,21)[0], pt(34,21)[1]), (pt(37,23)[0], pt(37,23)[1]), (pt(38,25)[0], pt(38,25)[1]),
            (pt(38,27)[0], pt(38,27)[1]), (pt(38,29)[0], pt(38,29)[1]), (pt(37,31)[0], pt(37,31)[1]),
            (pt(34,33)[0], pt(34,33)[1]), (pt(27,37)[0], pt(27,37)[1]), (pt(17,35)[0], pt(17,35)[1]),
            pt(12,27)]
    d.polygon([(x * S, y * S) for x, y in body], fill=INK)
    d.polygon([(x * S, y * S) for x, y in [pt(38,27), pt(45,21), pt(45,33)]], fill=INK)
    d.ellipse([((16.5 - 1.5) - 26) * sc * S + cx * S, (26 - 1.5 - 26) * sc * S + cy * S,
               ((16.5 + 1.5) - 26) * sc * S + cx * S, (26 + 1.5 - 26) * sc * S + cy * S], fill=PAPER)
fish(990, 190, 4.2)
# chips trio
for k, (x, y2, rot) in enumerate([(930, 330, -12), (985, 336, -3), (1040, 340, 8)]):
    d.rounded_rectangle([P(x, y2), P(x + 22, y2 + 62)], radius=6 * S, fill=INK)

# star line bottom right
d.text((P(790, 500)), "★ 4.7 ON GOOGLE", font=serif(23), fill=INK2)
d.text((P(790, 540)), "opened june 2026", font=serifm(19), fill=INK2)

img = img.resize((W, H), Image.LANCZOS)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
