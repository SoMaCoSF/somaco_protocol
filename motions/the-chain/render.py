#!/usr/bin/env python3
"""render.py - the-chain motion (somaco_protocol).
Deterministic PIL frames, 1280x720, 12 fps, 300 frames = 25.000 s, silent.
The delivery ledger as a hash chain: 280 records, prev = sha256 of the
previous raw line, verifier PASS 1680 / FAIL 0 (re-run 2026-11-29).
Every figure traces to motions/the-chain/BEATS.md. Run: python3 render.py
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
F_BIG = font(44, True)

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
    s = "THE CHAIN · THE DELIVERY LEDGER"
    d.text((W - 40 - tw(F_CHROME, s), 26), s, font=F_CHROME, fill=MUTED)
    d.line([(40, 56), (W - 40, 56)], fill=RULE, width=1)
    d.line([(40, 664), (W - 40, 664)], fill=RULE, width=1)
    d.text((40, 684), "verifier re-run by this crew · gen_selfport.py --verify", font=F_CHROME, fill=MUTED)
    s2 = "frame %d/%d" % (idx + 1, NFRAMES)
    d.text((W - 40 - tw(F_CHROME, s2), 684), s2, font=F_CHROME, fill=MUTED)

def beat_title(d, s):
    d.polygon(hexpts(52, 100, 7), fill=FAINT)
    d.text((70, 88), s, font=F_TITLE, fill=INK)

def record_card(d, cx, cy, w, head, rows, outline=EMERALD):
    x0, y0 = cx - w / 2, cy - 62
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 124], radius=10, fill=PANEL, outline=outline, width=2)
    ctext(d, cx, y0 + 16, head, F_BODY, INK)
    for i, (k, v, col) in enumerate(rows):
        d.text((x0 + 28, y0 + 52 + i * 26), k, font=F_SMALL, fill=MUTED)
        d.text((x0 + 118, y0 + 52 + i * 26), v, font=F_SMALL, fill=col)

# ---------- beat 1: one line ----------
def beat1(d, u, fr):
    beat_title(d, "1 · ONE LINE AT A TIME")
    ctext(d, W / 2, 168, "every delivery is one line in a file", F_SUM, INK)
    if u > 0.12:
        record_card(d, W / 2, 400, 560, "RECORD #1 · BUILD · 2026-10-30",
                    [("hash", "e2559dcc99…", INK), ("prev", "GENESIS", TXEM)])
    if u > 0.55:
        ctext(d, W / 2, 520, "the estate delivery ledger: one JSON line per delivery", F_BODY, MUTED)
    if u > 0.78:
        ctext(d, W / 2, 566, "append-only · nothing is edited, only added", F_BODY, TXEM)

# ---------- beat 2: the link ----------
BLOCKS = [
    ("#1", "e2559dcc99", "GENESIS"),
    ("#2", "53e3e7dada", "23abc82993"),
    ("#3", "d209fdc088", "1c883afa24"),
]
def beat2(d, u, fr):
    beat_title(d, "2 · EACH BLOCK CARRIES THE ONE BEFORE IT")
    bw, bh, y0 = 300, 150, 250
    xs = [110, 490, 870]
    for i, (num, h, p) in enumerate(BLOCKS):
        if u > 0.06 + i * 0.16:
            x = xs[i]
            d.rounded_rectangle([x, y0, x + bw, y0 + bh], radius=10, fill=PANEL,
                                outline=EMERALD if i == 0 else RULE, width=2)
            ctext(d, x + bw / 2, y0 + 14, "RECORD " + num, F_BODY, INK)
            d.text((x + 24, y0 + 56), "hash", font=F_SMALL, fill=MUTED)
            d.text((x + 96, y0 + 56), h + "…", font=F_SMALL, fill=INK)
            d.text((x + 24, y0 + 88), "prev", font=F_SMALL, fill=MUTED)
            d.text((x + 96, y0 + 88), p, font=F_SMALL, fill=TXEM if i else MUTED)
            if i and u > 0.06 + i * 0.16 + 0.08:
                ax = x - 74
                d.line([(ax, y0 + bh / 2), (ax + 56, y0 + bh / 2)], fill=MUTED, width=2)
                d.polygon([(ax + 56, y0 + bh / 2 - 5), (ax + 56, y0 + bh / 2 + 5), (ax + 66, y0 + bh / 2)], fill=MUTED)
    if u > 0.6:
        ctext(d, W / 2, 452, "prev = sha256 of the raw line before it", F_BODY, INK)
        ctext(d, W / 2, 486, "record #2 carries 23abc82993… · the hash of line 1, byte for byte", F_SMALL, MUTED)
    if u > 0.82:
        ctext(d, W / 2, 548, "change one byte anywhere and every link after it breaks", F_BODY, TXEM)

# ---------- shared: the 280 field ----------
COLS, ROWS, CW, CH, GX, GY, FX, FY = 20, 14, 46, 15, 6, 5, 103, 268
def field(d, n_lit, sweep_x=None):
    for r in range(ROWS):
        for c in range(COLS):
            i = r * COLS + c
            x = FX + c * (CW + GX); y = FY + r * (CH + GY)
            if i < n_lit:
                fill = PANEL2
                if sweep_x is not None and x + CW <= sweep_x: fill = (52, 44, 18)
                d.rectangle([x, y, x + CW, y + CH], fill=fill, outline=EMERALD)
            else:
                d.rectangle([x, y, x + CW, y + CH], outline=RULE)

# ---------- beat 3: 280 deep, typed ----------
TYPES = ["DIRECTIVE", "CLAIM", "RECEIPT", "SCORE", "QUESTION"]
def beat3(d, u, fr):
    beat_title(d, "3 · THE CHAIN GROWS TO 280")
    n = int(smooth(clamp01(u / 0.72)) * 280)
    field(d, n)
    ctext(d, W / 2, 226, "%d / 280 RECORDS" % n, F_SUM, INK if n == 280 else MUTED)
    if u > 0.6:
        ctext(d, W / 2, 566, "and the inputs are typed · the coord protocol speaks in records, not chatter", F_SMALL, MUTED)
    if u > 0.7:
        labels = TYPES
        widths = [tw(F_TINY, t) + 30 for t in labels]
        total = sum(widths) + 16 * (len(labels) - 1)
        x = (W - total) / 2
        for t, wch in zip(labels, widths):
            d.rounded_rectangle([x, 600, x + wch, 632], radius=6, fill=PANEL, outline=EMERALD)
            ctext(d, x + wch / 2, 608, t, F_TINY, TXEM)
            x += wch + 16

# ---------- beat 4: the sweep ----------
CHECKS = [("CHAIN", 280), ("HASH", 280), ("UUID", 840), ("UNIQUE", 280)]
def beat4(d, u, fr):
    beat_title(d, "4 · THE VERIFIER SWEEPS")
    sweep_x = FX + (COLS * (CW + GX)) * smooth(clamp01((u - 0.05) / 0.5))
    field(d, 280, sweep_x=sweep_x)
    if u > 0.05:
        d.line([(sweep_x, FY - 12), (sweep_x, FY + ROWS * (CH + GY) + 4)], fill=GOLD, width=2)
    y = 566
    shown = 0
    for i, (name, val) in enumerate(CHECKS):
        if u > 0.18 + i * 0.11:
            shown += val
            s = "%s %d" % (name, val)
            d.text((103 + i * 268, y), s, font=F_BODY, fill=INK)
            d.text((103 + i * 268 + tw(F_BODY, s) + 10, y), "PASS", font=F_BODY, fill=TXEM)
    if u > 0.68:
        ctext(d, W / 2, 610, "1680 CHECKS · 0 FAILURES", F_SUM, GOLD)

# ---------- beat 5: a floor ----------
def beat5(d, u, fr):
    beat_title(d, "5 · A FLOOR, NOT A CEILING")
    if u > 0.08:
        record_card(d, W / 2, 268, 560, "RECORD #280 · DOC · 2026-11-21",
                    [("hash", "3f3d54951e…", INK), ("prev", "679317e0a4…", TXEM)], outline=GOLD)
    if u > 0.34:
        ctext(d, W / 2, 396, "280 records deep · anyone can re-run the count", F_SUM, INK)
    if u > 0.52:
        ctext(d, W / 2, 448, "the verifier is a script, not a promise", F_BODY, MUTED)
    if u > 0.68:
        ctext(d, W / 2, 520, "OWED · records after 2026-11-21 are still being backfilled", F_SMALL, MUTED)
        ctext(d, W / 2, 548, "the chain is a floor", F_SMALL, MUTED)
    if u > 0.84:
        ctext(d, W / 2, 604, "IDENTITY IS INFRASTRUCTURE", F_BODY, GOLD)

BEATS = [beat1, beat2, beat3, beat4, beat5]
def frame(idx):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    b = min(4, idx // 60); u = (idx % 60) / 60
    BEATS[b](d, u, idx)
    chrome(d, idx)
    return img

if __name__ == "__main__":
    os.makedirs("frames", exist_ok=True)
    for i in range(NFRAMES):
        frame(i).save(f"frames/f{i:03d}.png")
    print("rendered", NFRAMES, "frames")
