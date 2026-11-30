#!/usr/bin/env python3
"""render.py - journey-field motion (somaco_protocol).
Ambient BACKGROUND loop for build.somacosf.com: PIL frames, 1280x720, 12 fps,
432 frames = 36.000 s, silent, seamless. Every frame on the page background
#0b0e0d. No text anywhere. Every driver is a function of the loop phase p in
[0,1) and returns to its rest value at p=1, so frame 432 == frame 0 by
construction (verified by pixel diff in the critic pass).
Strata and facts: motions/journey-field/BEATS.md (MATHS.md, FRACTAL.md,
PAGE-UUID.md). Run: python3 render.py
"""
import math, os
from PIL import Image, ImageDraw

W, H, FPS, NFRAMES = 1280, 720, 12, 432
PAPER = (11, 14, 13)  # #0b0e0d, the page background
PANEL = (20, 24, 21); PANEL2 = (26, 31, 27)
INK = (204, 211, 204); MUTED = (139, 148, 139); FAINT = (93, 102, 93)
RULE = (35, 42, 36); EMERALD = (46, 125, 95); GOLD = (201, 162, 39)
TXEM = (88, 175, 138)  # geometry only here (no text); EMERALD stays geometry too

def clamp01(x): return max(0.0, min(1.0, x))
def smooth(x):
    x = clamp01(x); return x * x * (3 - 2 * x)
def dim(c, a):
    """Colour c at strength a over the page background."""
    return tuple(round(PAPER[k] + (c[k] - PAPER[k]) * a) for k in range(3))
def mix(c1, c2, t):
    return tuple(round(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
def win(p, a, b, c, d):
    """Trapezoid window: 0 at a, 1 at b, holds to c, 0 at d. Zero at p=0,1."""
    if p <= a or p >= d: return 0.0
    if p < b: return smooth((p - a) / (b - a))
    if p <= c: return 1.0
    return 1.0 - smooth((p - c) / (d - c))
def hexpts(cx, cy, r):
    return [(cx + r * math.cos(math.pi / 6 + i * math.pi / 3),
             cy + r * math.sin(math.pi / 6 + i * math.pi / 3)) for i in range(6)]
def hash01(n):
    """Deterministic integer hash to [0,1): xmur3-flavoured, no state."""
    x = (n * 2654435761) & 0xFFFFFFFF
    x ^= x >> 15; x = (x * 2246822519) & 0xFFFFFFFF
    x ^= x >> 13; x = (x * 3266489917) & 0xFFFFFFFF
    x ^= x >> 16
    return x / 4294967296.0

# ---------- stratum 1: identity-seeded ordered-dither field ----------
def bayer8():
    m = [[0, 2], [3, 1]]
    n = 2
    while n < 8:
        big = [[0] * (2 * n) for _ in range(2 * n)]
        for y in range(n):
            for x in range(n):
                v = 4 * m[y][x]
                big[y][x] = v; big[y][x + n] = v + 2
                big[y + n][x] = v + 3; big[y + n][x + n] = v + 1
        m, n = big, 2 * n
    return m
BAYER = bayer8()
D_COLS, D_ROWS, D_PITCH, D_CELL = 11, 3, 48, 40
D_OX, D_OY = 96, 530

def dither(d, p):
    t = smooth((p - 0.10) / 0.55) * (1.0 - smooth((p - 0.86) / 0.12))
    if t <= 0: return
    for cy in range(D_ROWS):
        for cx in range(D_COLS):
            ci = cy * D_COLS + cx
            off = hash01(ci * 7 + 1) * 0.30
            lt = clamp01((t * 1.30 - off) / 0.70)
            if lt <= 0: continue
            x0 = D_OX + cx * D_PITCH; y0 = D_OY + cy * D_PITCH
            bright = 0.55 if ci % 7 == 0 else 0.38
            col = dim(TXEM if ci % 7 == 0 else EMERALD, bright)
            lim = lt * 64.0
            for gy in range(8):
                for gx in range(8):
                    if BAYER[gy][gx] < lim:
                        px = x0 + 3 + gx * 5; py = y0 + 3 + gy * 5
                        d.rectangle([px, py, px + 1, py + 1], fill=col)

# ---------- stratum 2: hex crystal, bands 3/6/9/12 ----------
CR_C, CR_R = (320, 352), 138
BANDS = [(3, 0.38, 6), (6, 0.58, 12), (9, 0.79, 18), (12, 1.00, 24)]

def crystal(d, p):
    cx, cy = CR_C
    master = 1.0 - smooth((p - 0.88) / 0.10)
    # spokes + centre are rest-state geometry: constant at every phase,
    # frame 0 included, or the seam cannot close
    for vx, vy in hexpts(cx, cy, CR_R):
        d.line([(cx, cy), (vx, vy)], fill=dim(RULE, 0.8), width=1)
    d.polygon(hexpts(cx, cy, 11), outline=dim(FAINT, 0.55), width=1)
    for i, (depth, frac, facets) in enumerate(BANDS):
        t0 = 0.08 + i * 0.09
        settle = smooth((p - t0) / 0.07) * master
        if settle <= 0: continue
        r = CR_R * frac
        gold = win(p, t0, t0 + 0.012, t0 + 0.025, t0 + 0.055)
        base = mix(EMERALD, GOLD, gold)
        a = 0.16 + 0.30 * settle + 0.35 * gold
        if gold > 0.03:
            d.polygon(hexpts(cx, cy, r), outline=dim(base, a * 0.35), width=3)
        d.polygon(hexpts(cx, cy, r), outline=dim(base, a), width=1)
        # facet dots: 2 x depth, as the crest computes them, placed ON the
        # ring perimeter (a circle of radius r spills past the hex edges,
        # whose apothem is 0.866r, and reads as scatter)
        verts = hexpts(cx, cy, r)
        for k in range(facets):
            s = (k / facets) * 6.0  # perimeter position, edge length = r
            e = int(s) % 6; f = s - int(s)
            x1, y1 = verts[e]; x2, y2 = verts[(e + 1) % 6]
            fx, fy = x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
            fa = a * (0.85 if k % 2 == 0 else 0.5)
            d.ellipse([fx - 1.6, fy - 1.6, fx + 1.6, fy + 1.6], fill=dim(base, fa))

# ---------- stratum 3: GeoHex field, add-only 1 -> 7 -> 49 ----------
GH_C, GH_R = (700, 298), 92
GH_DIRS = [(math.cos(math.pi / 3 * k), math.sin(math.pi / 3 * k)) for k in range(6)]

def geohex(d, p):
    cx, cy = GH_C
    a_child = win(p, 0.15, 0.35, 0.82, 0.93)
    a_grand = win(p, 0.42, 0.62, 0.78, 0.88)
    # factors 0.64 / 0.32 keep children and grandchildren strictly inside
    # the parent frame: 0.64 + 0.32*0.64 + 0.32*0.32 = 0.947 < 1
    rc = GH_R * 0.32
    centres = [(cx + GH_R * 0.64 * dx, cy + GH_R * 0.64 * dy) for dx, dy in GH_DIRS]
    if a_grand > 0:
        for gx, gy in [(cx, cy)] + centres:
            for dx, dy in GH_DIRS:
                hx, hy = gx + rc * 0.64 * dx, gy + rc * 0.64 * dy
                d.polygon(hexpts(hx, hy, rc * 0.32), outline=dim(EMERALD, 0.30 * a_grand), width=1)
            d.polygon(hexpts(gx, gy, rc * 0.32), outline=dim(EMERALD, 0.30 * a_grand), width=1)
    if a_child > 0:
        for gx, gy in centres:
            d.polygon(hexpts(gx, gy, rc), outline=dim(TXEM, 0.34 * a_child), width=1)
        d.polygon(hexpts(cx, cy, rc), outline=dim(TXEM, 0.34 * a_child), width=1)
    # the parent is retained as a frame at every phase, rest state included
    d.polygon(hexpts(cx, cy, GH_R), outline=dim(EMERALD, 0.42), width=1)

# ---------- stratum 4: registry tree ----------
TR_P = (1062, 208)
TR_CH = [(968, 302), (1062, 320), (1156, 302)]
TR_GC = [(1024, 398), (1100, 398)]

def tree(d, p):
    px, py = TR_P
    nodes = [(px, py, 25)] + [(x, y, 18) for x, y in TR_CH] + [(x, y, 11) for x, y in TR_GC]
    # links
    for x, y in TR_CH:
        d.line([(px, py), (x, y)], fill=dim(RULE, 0.9), width=1)
    for x, y in TR_GC:
        d.line([(TR_CH[1][0], TR_CH[1][1]), (x, y)], fill=dim(RULE, 0.9), width=1)
    # pulses: one link at a time, parent -> child, then middle child -> grandchild
    legs = [(TR_P, TR_CH[0], 0.26), (TR_P, TR_CH[1], 0.40), (TR_P, TR_CH[2], 0.54),
            (TR_CH[1], TR_GC[0], 0.66), (TR_CH[1], TR_GC[1], 0.74)]
    bumps = {}
    for (ax, ay), (bx, by), t0 in legs:
        q = clamp01((p - t0) / 0.09)
        if 0 < q < 1:
            x, y = ax + (bx - ax) * q, ay + (by - ay) * q
            d.ellipse([x - 2.2, y - 2.2, x + 2.2, y + 2.2], fill=dim(TXEM, 0.65))
        # bump window must close by p=0.96 or the seam cannot close
        bumps[(bx, by)] = max(bumps.get((bx, by), 0.0), win(p, t0 + 0.08, t0 + 0.11, t0 + 0.16, t0 + 0.22))
    for x, y, r in nodes:
        a = 0.40 + 0.45 * bumps.get((x, y), 0.0)
        d.polygon(hexpts(x, y, r), outline=dim(EMERALD, a), width=1)

# ---------- stratum 5: the 128-bit field bar ----------
FIELDS = [12, 12, 24, 4, 12, 2, 4, 16, 42]  # MATHS.md: sums to 128
BAR_X0, BAR_X1, BAR_Y, BAR_H = 660, 1200, 560, 30

def fieldbar(d, p):
    d.line([(BAR_X0, BAR_Y + BAR_H + 8), (BAR_X1, BAR_Y + BAR_H + 8)], fill=dim(RULE, 0.9), width=1)
    dissolve = 1.0 - smooth((p - 0.87) / 0.10)
    if dissolve <= 0: return
    total = BAR_X1 - BAR_X0; x = BAR_X0
    for i, bits in enumerate(FIELDS):
        w = total * bits / 128
        a = clamp01((p - (0.45 + i * 0.018)) / 0.10) * dissolve
        if a > 0:
            fw = w * a
            if fw > 2:
                tone = PANEL2 if i % 2 == 0 else PANEL
                fill = mix(tone, EMERALD, 0.20)
                d.rectangle([x, BAR_Y, x + fw - 2, BAR_Y + BAR_H], fill=fill)
                d.line([(x, BAR_Y), (x + fw - 2, BAR_Y)], fill=dim(EMERALD, 0.35 * a), width=1)
        x += w

# ---------- stratum 6: the five-station rail + record chip ----------
RAIL_Y = 92
SX = [170, 395, 620, 845, 1070]
STATIONS = 5

def rail(d, p):
    d.line([(90, RAIL_Y), (1190, RAIL_Y)], fill=dim(RULE, 0.9), width=1)
    for x in SX:
        d.polygon(hexpts(x, RAIL_Y, 13), outline=dim(FAINT, 0.6), width=1)
    env = win(p, 0.03, 0.08, 0.90, 0.97)
    if env <= 0: return
    t = clamp01((p - 0.05) / 0.83)
    pos = t * (STATIONS - 1)
    i0 = min(STATIONS - 2, int(pos)); frac = smooth(pos - i0)
    cx = SX[i0] + (SX[i0 + 1] - SX[i0]) * frac
    cy = RAIL_Y - 46
    receipt = win(p, 0.862, 0.878, 0.895, 0.925)
    edge = mix(EMERALD, GOLD, receipt)
    a = env * (0.55 + 0.45 * receipt)
    d.line([(cx, cy + 17), (cx, RAIL_Y - 15)], fill=dim(FAINT, 0.6 * env), width=1)
    d.rounded_rectangle([cx - 33, cy - 16, cx + 33, cy + 16], radius=6,
                        outline=dim(edge, a), width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=dim(edge, a))
    if receipt > 0.03:  # the receipt moment: one gold mark at the last station
        sx = SX[STATIONS - 1]
        d.polygon(hexpts(sx, RAIL_Y, 17), outline=dim(GOLD, 0.75 * receipt), width=2)

def frame(idx):
    p = (idx % NFRAMES) / NFRAMES
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    dither(d, p)
    crystal(d, p)
    geohex(d, p)
    tree(d, p)
    fieldbar(d, p)
    rail(d, p)
    return img

def frame_at_phase(p):
    """Frame at an exact phase (seam check renders p=1.0)."""
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    dither(d, p); crystal(d, p); geohex(d, p); tree(d, p); fieldbar(d, p); rail(d, p)
    return img

if __name__ == "__main__":
    os.makedirs("frames", exist_ok=True)
    for i in range(NFRAMES):
        frame(i).save(f"frames/f{i:03d}.png")
    frame(0).save("poster.png")
    print("rendered", NFRAMES, "frames + poster.png")
