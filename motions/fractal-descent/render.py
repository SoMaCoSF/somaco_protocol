#!/usr/bin/env python3
"""render.py - fractal-descent motion (somaco_protocol, follow-up render).
Deterministic PIL frames, 1280x720, 12 fps, 360 frames = 30.000 s, silent.
Spec: motions/BEATS.md section 2. Dither treatment per docs/FRACTAL.md:
ordered Bayer order, identity-derived (pure function of cell + point index,
integer hash only; no random module). Avatar payload survival is UNVERIFIED
and is never depicted as proven; no payload decoding is shown at all.
Run: python3 render.py
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, NFRAMES = 1280, 720, 12, 360
PAPER = (11, 14, 13); PANEL = (20, 24, 21); PANEL2 = (26, 31, 27)
INK = (204, 211, 204); MUTED = (139, 148, 139); FAINT = (93, 102, 93)
RULE = (35, 42, 36); EMERALD = (46, 125, 95); GOLD = (201, 162, 39)
TXEM = (88, 175, 138)  # emerald at text contrast (7.31:1 on PAPER); EMERALD stays geometry
FD = "/usr/share/fonts/truetype/dejavu/"
def font(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"), sz)
F_TITLE = font(19, True); F_BODY = font(17); F_SMALL = font(14); F_TINY = font(12)
F_SUM = font(24, True); F_CHROME = font(13); F_CHROME_B = font(13, True)

def tw(fnt, s): return fnt.getlength(s)
def ctext(d, cx, y, s, fnt, fill):
    d.text((cx - tw(fnt, s) / 2, y), s, font=fnt, fill=fill)
def clamp01(x): return max(0.0, min(1.0, x))
def smooth(x):
    x = clamp01(x); return x * x * (3 - 2 * x)
def hexpts(cx, cy, r):
    return [(cx + r * math.cos(math.pi / 6 + i * math.pi / 3),
             cy + r * math.sin(math.pi / 6 + i * math.pi / 3)) for i in range(6)]

def det01(n):
    """Deterministic fraction in [0,1) from an integer key (xmur-style mix)."""
    x = (n * 2654435761) & 0xFFFFFFFF
    x ^= x >> 15; x = (x * 2246822519) & 0xFFFFFFFF
    x ^= x >> 13; x = (x * 3266489917) & 0xFFFFFFFF
    x ^= x >> 16
    return x / 4294967296.0

def bayer_order(k, n):
    """Threshold for point k of n in a recursive Bayer-style order:
    bit-reversed index fraction, deterministic, no random module."""
    bits = max(1, (n - 1).bit_length())
    r = 0
    for i in range(bits):
        r = (r << 1) | ((k >> i) & 1)
    return r / float(1 << bits)

def chrome(d, idx):
    d.text((40, 26), "SOMACO PROTOCOL", font=F_CHROME_B, fill=INK)
    s = "FRACTAL DESCENT · THE FIELD AT EVERY SCALE"
    d.text((W - 40 - tw(F_CHROME, s), 26), s, font=F_CHROME, fill=MUTED)
    d.line([(40, 56), (W - 40, 56)], fill=RULE, width=1)
    d.line([(40, 664), (W - 40, 664)], fill=RULE, width=1)
    d.text((40, 684), "every figure traces to the build record · build.somacosf.com", font=F_CHROME, fill=MUTED)
    s2 = "frame %d/%d" % (idx + 1, NFRAMES)
    d.text((W - 40 - tw(F_CHROME, s2), 684), s2, font=F_CHROME, fill=MUTED)

def beat_title(d, s):
    d.polygon(hexpts(52, 100, 7), fill=FAINT)
    d.text((70, 88), s, font=F_TITLE, fill=INK)

def dither_in_hex(d, cx, cy, r, prog, seed):
    """Ordered-Bayer dither points inside a hex cell, a pure function of
    (cell seed, point index). Points appear in Bayer order as prog rises;
    settled points wear TXEM, fresh points FAINT. Returns count shown."""
    n = 42
    shown = 0
    for k in range(n):
        if bayer_order(k, n) >= prog: continue
        shown += 1
        a = det01(seed * 1000 + k * 7 + 1) * 2 * math.pi
        rad = (0.18 + 0.72 * det01(seed * 1000 + k * 13 + 5)) * (r - 7)
        px, py = cx + rad * math.cos(a), cy + rad * math.sin(a)
        col = TXEM if bayer_order(k, n) < prog - 0.25 else FAINT
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=col)
    return shown

def hex_cluster(d, cx, cy, R, prog_sub, prog_dither, active_child=None):
    """Parent hex frame + 7 children (add-only subdivision)."""
    rc = R / 3.0
    ring = [(0, 0)]
    for i in range(6):
        ang = math.radians(60 * i)
        ring.append((math.sqrt(3) * rc * math.cos(ang), math.sqrt(3) * rc * math.sin(ang)))
    for j, (dx, dy) in enumerate(ring):
        a = clamp01(prog_sub * 7 - j * 0.55)
        if a <= 0: continue
        col = GOLD if (active_child == j) else EMERALD
        pts = [(cx + dx + (px - (cx + dx)) * a, cy + dy + (py - (cy + dy)) * a)
               for (px, py) in hexpts(cx + dx, cy + dy, rc)]
        d.polygon(pts, outline=col, width=2)
        if prog_dither > 0:
            dither_in_hex(d, cx + dx, cy + dy, rc, clamp01(prog_dither - j * 0.06), seed=j + 1)
    d.polygon(hexpts(cx, cy, R), outline=MUTED, width=2)

# ---------- beat 1: the field ----------
FIELDS = [("type", 12), ("namespace", 12), ("ts/coords", 24), ("version", 4),
          ("fractal", 12), ("variant", 2), ("provenance", 4), ("sig", 16), ("tail", 42)]
def beat1(d, u, fr):
    beat_title(d, "1 · THE FRACTAL FIELD")
    x0, x1, y0, hh = 90, 1190, 250, 64
    total_w = x1 - x0; x = x0; fx0 = fx1 = None
    for i, (name, bits) in enumerate(FIELDS):
        w = total_w * bits / 128
        a = clamp01((u - 0.04 - i * 0.03) / 0.12)
        if a > 0 and w * a > 3:
            isf = (name == "fractal")
            d.rectangle([x, y0, x + w * a - 2, y0 + hh],
                        fill=PANEL2 if isf else (PANEL if i % 2 == 0 else PANEL2),
                        outline=GOLD if isf else RULE, width=2 if isf else 1)
            if a > 0.85: ctext(d, x + w / 2, y0 + 22, str(bits), F_BODY, GOLD if isf else MUTED)
        if name == "fractal": fx0, fx1 = x, x + w
        x += w
    if u > 0.35:
        ctext(d, W / 2, 344, "128 bits · one segment carries the descent", F_SMALL, MUTED)
    # expansion of the fractal segment into its three sub-fields
    subs = [("DEPTH", "4"), ("DOMAIN", "4"), ("GENERATION", "4")]
    bw, gap, by = 300, 40, 420
    bx = (W - (3 * bw + 2 * gap)) / 2
    for i, (nm, bt) in enumerate(subs):
        if u > 0.42 + i * 0.1:
            x = bx + i * (bw + gap)
            d.rounded_rectangle([x, by, x + bw, by + 92], radius=8, fill=PANEL, outline=EMERALD, width=2)
            ctext(d, x + bw / 2, by + 14, nm, F_BODY, INK)
            ctext(d, x + bw / 2, by + 48, bt + " bits", F_SMALL, TXEM)
            mid = fx0 + (fx1 - fx0) * (i + 0.5) / 3
            d.line([(mid, y0 + hh), (x + bw / 2, by)], fill=FAINT, width=1)
    if u > 0.78:
        ctext(d, W / 2, 566, "every identity knows where it sits in the descent", F_BODY, TXEM)

# ---------- beat 2: first descent ----------
def beat2(d, u, fr):
    beat_title(d, "2 · DESCENT")
    cx, cy, R = W / 2, 330, 165
    hex_cluster(d, cx, cy, R, smooth((u - 0.08) / 0.5), clamp01((u - 0.3) / 0.55))
    if u > 0.55:
        ctext(d, W / 2, 540, "one cell becomes seven; the parent remains the frame", F_BODY, INK)
    if u > 0.78:
        ctext(d, W / 2, 578, "nothing is replaced; detail is added", F_BODY, TXEM)

# ---------- beat 3: second descent (carrying) ----------
def beat3(d, u, fr):
    beat_title(d, "3 · THE SAME, SMALLER")
    cx, cy, R = W / 2, 320, 150
    # the chosen child, magnified: same cluster structure at the child scale
    hex_cluster(d, cx, cy, R, smooth((u - 0.05) / 0.45), clamp01((u - 0.25) / 0.5), active_child=0)
    # crest bands 3 / 6 / 9 / 12 ring the field and name themselves
    bands = [3, 6, 9, 12]
    for i, b in enumerate(bands):
        if u > 0.3 + i * 0.11:
            rr = R + 26 + i * 17
            d.polygon(hexpts(cx, cy, rr), outline=EMERALD if i < 3 else GOLD, width=1)
            ang = math.radians(-92 + i * 30)
            ctext(d, cx + (rr + 4) * math.cos(ang), cy + (rr + 4) * math.sin(ang) - 6,
                  str(b), F_TINY, GOLD if i == 3 else MUTED)
    if u > 0.6:
        ctext(d, W / 2, 548, "bands 3 · 6 · 9 · 12", F_BODY, INK)
    if u > 0.74:
        ctext(d, W / 2, 584, "the child field carries the parent's structure", F_BODY, MUTED)
    if u > 0.88:
        ctext(d, W / 2, 620, "surface-stable: the read is the same at every scale", F_SMALL, TXEM)

# ---------- beat 4: dither is a statistic ----------
def beat4(d, u, fr):
    beat_title(d, "4 · DITHER")
    cols, rows, cw, chh = 28, 11, 34, 26
    gx, gy = (W - cols * cw) / 2, 210
    total = cols * rows
    prog = clamp01((u - 0.1) / 0.7)
    resolved = 0
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            on = bayer_order(k, total) < prog
            x, y = gx + c * cw, gy + r * chh
            if on:
                resolved += 1
                d.rectangle([x + 2, y + 2, x + cw - 2, y + chh - 2], fill=PANEL2, outline=EMERALD)
                d.ellipse([x + cw / 2 - 2, y + chh / 2 - 2, x + cw / 2 + 2, y + chh / 2 + 2], fill=TXEM)
            else:
                d.rectangle([x + 2, y + 2, x + cw - 2, y + chh - 2], outline=RULE)
    ctext(d, W / 2, 524, "cells resolved: %d (computed per frame)" % resolved, F_BODY, GOLD if resolved == total else INK)
    if u > 0.62:
        ctext(d, W / 2, 566, "density displayed is a statistic, captioned as such", F_BODY, MUTED)
    if u > 0.8:
        ctext(d, W / 2, 602, "point fields are math, not physical space", F_BODY, MUTED)

# ---------- beat 5: return ----------
def beat5(d, u, fr):
    beat_title(d, "5 · EVERY LEVEL HOLDS")
    cx, cy = W / 2, 330
    scales = [(200, 0.1, MUTED, MUTED, "depth 0"), (128, 0.32, EMERALD, TXEM, "depth 1"), (64, 0.54, GOLD, GOLD, "depth 2")]
    for R, gate, col, tcol, lab in scales:
        if u > gate:
            d.polygon(hexpts(cx, cy, R), outline=col, width=2)
            rc = R / 3.0
            for i in range(6):
                ang = math.radians(60 * i)
                d.polygon(hexpts(cx + math.sqrt(3) * rc * math.cos(ang),
                                 cy + math.sqrt(3) * rc * math.sin(ang), rc), outline=RULE, width=1)
            d.polygon(hexpts(cx, cy, rc), outline=RULE, width=1)
            d.text((cx + R + 16, cy - R * 0.5 - 8), lab, font=F_TINY, fill=tcol)
    if u > 0.66:
        ctext(d, W / 2, 566, "descend as far as the record goes", F_BODY, INK)
    if u > 0.78:
        ctext(d, W / 2, 600, "the identity does not change on the way down", F_BODY, MUTED)
    if u > 0.9:
        ctext(d, W / 2, 634, "IDENTITY IS INFRASTRUCTURE", F_BODY, GOLD)

BEATS = [beat1, beat2, beat3, beat4, beat5]
def frame(idx):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    b = min(4, idx // 72); u = (idx % 72) / 72
    BEATS[b](d, u, idx)
    chrome(d, idx)
    return img

if __name__ == "__main__":
    os.makedirs("frames", exist_ok=True)
    for i in range(NFRAMES):
        frame(i).save(f"frames/f{i:03d}.png")
    print("rendered", NFRAMES, "frames")
