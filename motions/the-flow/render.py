#!/usr/bin/env python3
"""render.py - the-flow motion (somaco_protocol, Arm 7).
Deterministic PIL frames, 1280x720, 12 fps, 300 frames = 25.000 s, silent.
Five stations: RECORD, TYPED IDENTITY, GATE, WITNESS, SURFACE.
Every figure traces to motions/BEATS.md facts sources. Run: python3 render.py
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, NFRAMES = 1280, 720, 12, 300
PAPER = (11, 14, 13); PANEL = (20, 24, 21); PANEL2 = (26, 31, 27)
INK = (204, 211, 204); MUTED = (139, 148, 139); FAINT = (93, 102, 93)
RULE = (35, 42, 36); EMERALD = (46, 125, 95); GOLD = (201, 162, 39)
TXEM = (88, 175, 138)  # emerald at text contrast (7.31:1 on PAPER); EMERALD stays geometry
FD = "/usr/share/fonts/truetype/dejavu/"
def font(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"), sz)
F_TITLE = font(19, True); F_BODY = font(17); F_SMALL = font(14); F_TINY = font(12)
F_SUM = font(24, True); F_CHROME = font(13); F_CHROME_B = font(13, True)

STATIONS = ["RECORD", "TYPED IDENTITY", "GATE", "WITNESS", "SURFACE"]
SX = [170, 395, 620, 845, 1070]
RAIL_Y = 215

def tw(fnt, s): return fnt.getlength(s)
def ctext(d, cx, y, s, fnt, fill):
    d.text((cx - tw(fnt, s) / 2, y), s, font=fnt, fill=fill)
def clamp01(x): return max(0.0, min(1.0, x))
def smooth(x):
    x = clamp01(x); return x * x * (3 - 2 * x)
def hexpts(cx, cy, r):
    return [(cx + r * math.cos(math.pi / 6 + i * math.pi / 3),
             cy + r * math.sin(math.pi / 6 + i * math.pi / 3)) for i in range(6)]

def chrome(d, idx):
    d.text((40, 26), "SOMACO PROTOCOL", font=F_CHROME_B, fill=INK)
    s = "THE FLOW · FIVE STATIONS"
    d.text((W - 40 - tw(F_CHROME, s), 26), s, font=F_CHROME, fill=MUTED)
    d.line([(40, 56), (W - 40, 56)], fill=RULE, width=1)
    d.line([(40, 664), (W - 40, 664)], fill=RULE, width=1)
    d.text((40, 684), "every figure traces to the build record · build.somacosf.com", font=F_CHROME, fill=MUTED)
    s2 = "frame %d/%d" % (idx + 1, NFRAMES)
    d.text((W - 40 - tw(F_CHROME, s2), 684), s2, font=F_CHROME, fill=MUTED)

def beat_title(d, s):
    d.polygon(hexpts(52, 100, 7), fill=FAINT)
    d.text((70, 88), s, font=F_TITLE, fill=INK)

def rail(d, beat):
    d.line([(90, RAIL_Y), (1190, RAIL_Y)], fill=RULE, width=2)
    for i, x in enumerate(SX):
        if i < beat: col, lab = EMERALD, MUTED
        elif i == beat: col, lab = GOLD, INK
        else: col, lab = RULE, MUTED
        d.polygon(hexpts(x, RAIL_Y, 17), outline=col, width=2)
        ctext(d, x, RAIL_Y - 8, str(i + 1), F_SMALL, TXEM if i < beat else (GOLD if i == beat else MUTED))
        ctext(d, x, RAIL_Y + 30, STATIONS[i], F_TINY, lab)

def chip_x(idx):
    b = min(4, idx // 60); u = (idx % 60) / 60
    start = 30 if b == 0 else SX[b - 1]
    return start + (SX[b] - start) * smooth(u * 1.6)

def chip(d, idx):
    b = min(4, idx // 60); u = (idx % 60) / 60
    cx = chip_x(idx); cy = RAIL_Y - 62
    d.line([(cx, cy + 24), (cx, RAIL_Y - 18)], fill=FAINT, width=1)
    d.rounded_rectangle([cx - 76, cy - 24, cx + 76, cy + 24], radius=8, fill=PANEL2, outline=EMERALD, width=2)
    ctext(d, cx, cy - 17, "A RECORD", F_SMALL, INK)
    sub, col = "", MUTED
    if b >= 2 or (b == 1 and u > 0.55): sub = "IMBUUID SET"
    if b == 2 and u > 0.55: sub = "IMBUUID · GATED"
    if b >= 3 and u > (0.45 if b == 3 else 0.0): sub, col = "+ RECEIPT", GOLD
    if sub: ctext(d, cx, cy + 3, sub, F_TINY, col)

# ---------- beat 1: record ----------
def beat1(d, u, fr):
    beat_title(d, "1 · RECORD · A THING ENTERS")
    ctext(d, W / 2, 330, "a thing enters as a record", F_SUM, INK)
    l1 = "an element in a model · a voxel over a vineyard"
    l2 = "a panel on a desktop · a task claimed by an agent"
    k1 = int(clamp01((u - 0.15) / 0.35) * len(l1))
    k2 = int(clamp01((u - 0.45) / 0.35) * len(l2))
    if k1: ctext(d, W / 2, 410, l1[:k1], F_BODY, MUTED)
    if k2: ctext(d, W / 2, 448, l2[:k2], F_BODY, MUTED)
    if u > 0.82:
        ctext(d, W / 2, 540, "it enters as a record, nothing more", F_BODY, TXEM)

# ---------- beat 2: typed identity ----------
FIELDS = [("type", 12), ("namespace", 12), ("ts/coords", 24), ("version", 4),
          ("fractal", 12), ("variant", 2), ("provenance", 4), ("sig", 16), ("tail", 42)]
def beat2(d, u, fr):
    beat_title(d, "2 · TYPED IDENTITY · THE RECORD RECEIVES ITS IMBUUID")
    x0, x1, y0, hh = 90, 1190, 340, 72
    total_w = x1 - x0; x = x0
    for i, (name, bits) in enumerate(FIELDS):
        w = total_w * bits / 128
        a = clamp01((u - i * 0.05) / 0.16)
        if a > 0 and w * a > 3:
            d.rectangle([x, y0, x + w * a - 2, y0 + hh], fill=PANEL if i % 2 == 0 else PANEL2, outline=RULE)
            if a > 0.85: ctext(d, x + w / 2, y0 + 26, str(bits), F_BODY, MUTED)
        x += w
    legend = "type 12 · namespace 12 · ts/coords 24 · version 4 · fractal 12 · variant 2 · provenance 4 · sig 16 · tail 42"
    if u > 0.3: ctext(d, W / 2, 438, legend, F_SMALL, MUTED)
    shown = 0; acc = []
    for i, (name, bits) in enumerate(FIELDS):
        if u > i * 0.05 + 0.16: shown += bits; acc.append(str(bits))
    if acc:
        s = " + ".join(acc) + " = " + str(shown) + (" BITS" if shown == 128 else "")
        ctext(d, W / 2, 492, s, F_SUM, GOLD if shown == 128 else MUTED)
    pw = tw(F_TINY, "PROVISIONAL") + 28
    d.rounded_rectangle([x1 - pw, 296, x1, 326], radius=6, outline=MUTED)
    ctext(d, x1 - pw / 2, 304, "PROVISIONAL", F_TINY, MUTED)
    if u > 0.66:
        ctext(d, W / 2, 566, "the tail is DERIVED from the record · never random", F_BODY, INK)

# ---------- beat 3: gate ----------
def beat3(d, u, fr):
    beat_title(d, "3 · GATE · CAPABILITY MEETS THE CEILING")
    base, ceil_y = 580, 380
    d.line([(240, ceil_y), (620, ceil_y)], fill=GOLD, width=2)
    d.text((632, ceil_y - 30), "CEILING (carried by the identity)", font=F_TINY, fill=GOLD)
    rise = smooth((u - 0.05) / 0.45)
    top_full = base - 250 * rise            # unclamped request top (overshoots)
    top = max(top_full, ceil_y)             # clamped at the ceiling
    if rise > 0:
        d.rectangle([330, top, 410, base], fill=EMERALD)
        if top_full < ceil_y:              # the part that does not proceed
            d.rectangle([330, top_full, 410, ceil_y], outline=MUTED, width=2)
            mid = (top_full + ceil_y) / 2
            d.line([(322, mid - 8), (418, mid + 8)], fill=MUTED, width=2)
    d.text((300, base + 14), "REQUEST", font=F_TINY, fill=MUTED)
    if u > 0.58:
        d.text((140, 300), "what exceeds the ceiling", font=F_BODY, fill=INK)
        d.text((140, 328), "does not proceed", font=F_BODY, fill=INK)
    # attenuation steps, right side
    sx0, sy0 = 760, 430
    labels = ["parent", "child", "grandchild"]
    for i in range(3):
        if u > 0.2 + i * 0.14:
            x = sx0 + i * 130; hgt = 120 - i * 36; y = sy0 + (120 - hgt)
            d.rectangle([x, y, x + 104, sy0 + 120], fill=PANEL if i == 0 else PANEL2, outline=EMERALD if i == 0 else RULE)
            ctext(d, x + 52, sy0 + 128, labels[i], F_TINY, MUTED)
            if i: ctext(d, x - 13, y - 4, "<=", F_BODY, MUTED)
    if u > 0.66:
        d.text((760, 596), "attenuation runs one way: down", font=F_SMALL, fill=MUTED)

# ---------- beat 4: witness ----------
def beat4(d, u, fr):
    beat_title(d, "4 · WITNESS · THE ACT IS WITNESSED, THEN WRITTEN")
    y0 = 370; bw, bh, gap = 168, 78, 34
    x = 96
    for i in range(5):
        if u > 0.08 + i * 0.13:
            d.rounded_rectangle([x, y0, x + bw, y0 + bh], radius=8,
                                fill=PANEL if i < 4 else PANEL2, outline=EMERALD if i < 4 else GOLD, width=2)
            ctext(d, x + bw / 2, y0 + 16, "record n" + ("-%d" % (4 - i) if i < 4 else ""), F_SMALL, INK)
            ctext(d, x + bw / 2, y0 + 42, "hash-linked" if i < 4 else "the act, sealed", F_TINY, MUTED)
            if i < 4 and u > 0.08 + (i + 1) * 0.13:
                ax = x + bw + 4
                d.line([(ax, y0 + bh / 2), (ax + gap - 8, y0 + bh / 2)], fill=MUTED, width=2)
                d.polygon([(ax + gap - 8, y0 + bh / 2 - 5), (ax + gap - 8, y0 + bh / 2 + 5), (ax + gap, y0 + bh / 2)], fill=MUTED)
        x += bw + gap
    if u > 0.55:
        ctext(d, W / 2, 500, "append-only · each block points at the record before it", F_BODY, INK)
    if u > 0.72:
        ctext(d, W / 2, 556, "the estate ledger: 280 records · chain verified 1680 pass / 0 fail", F_SMALL, MUTED)

# ---------- beat 5: surface ----------
def beat5(d, u, fr):
    beat_title(d, "5 · SURFACE · WHERE PEOPLE WORK")
    cards = ["MAP", "PANEL", "PAGE"]
    x = 150
    for i, c in enumerate(cards):
        lit = u > 0.12 + i * 0.14
        d.rounded_rectangle([x, 350, x + 280, 446], radius=10, fill=PANEL,
                            outline=EMERALD if lit else RULE, width=2)
        ctext(d, x + 140, 378, c, F_SUM, INK if lit else FAINT)
        if lit: ctext(d, x + 140, 416, "receipt attached", F_TINY, GOLD)
        x += 350
    if u > 0.55:
        ctext(d, W / 2, 500, "the thing appears where people work; its receipt travels with it", F_BODY, MUTED)
    if u > 0.68:
        ctext(d, W / 2, 552, "NOTHING EXITS WITHOUT A RECEIPT.", F_SUM, INK)
    if u > 0.84:
        ctext(d, W / 2, 604, "IDENTITY IS INFRASTRUCTURE", F_BODY, GOLD)

BEATS = [beat1, beat2, beat3, beat4, beat5]
def frame(idx):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    b = min(4, idx // 60); u = (idx % 60) / 60
    BEATS[b](d, u, idx)
    rail(d, b)
    chip(d, idx)
    chrome(d, idx)
    return img

if __name__ == "__main__":
    os.makedirs("frames", exist_ok=True)
    for i in range(NFRAMES):
        frame(i).save(f"frames/f{i:03d}.png")
    print("rendered", NFRAMES, "frames")
