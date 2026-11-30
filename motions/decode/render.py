#!/usr/bin/env python3
"""render.py - decode motion (somaco_protocol, follow-up render).
Deterministic PIL frames, 1280x720, 12 fps, 300 frames = 25.000 s, silent.
Spec: motions/BEATS.md section 3. Every UUID below is dereferenced verbatim
from docs/PAGE-UUID.md section 5 (minted PROVISIONAL, codec-run, stranger
verified); none is invented here. Run: python3 render.py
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
F_UUID = font(15); F_UUID_S = font(11)

# --- registry, dereferenced from docs/PAGE-UUID.md section 5 (PROVISIONAL) ---
PAGE_UUID = "551efea8-49e0-8200-8c00-0275da8b7094"
SECTIONS = [
    ("premise",    "THE PREMISE",    "551efe63-a5b9-8301-8c00-0236babb70f2", "95e5de6e9551c676"),
    ("flow",       "THE FLOW",       "551efec3-5fdd-8302-8c00-0219d39643d9", "e2250176268f02cf"),
    ("schema",     "THE SCHEMA",     "551efe27-1fdb-8303-8c00-02b0f06a45de", "be5fa653ab676f1f"),
    ("math",       "THE MATH",       "551efe40-dbc5-8304-8c00-0152d88abf05", "487c4d263df7bd54"),
    ("omarchy",    "OMARCHY LIVE",   "551efed6-1f86-8305-8c00-0292a8cc1c84", "f04ad3a8ddffd353"),
    ("executable", "ONE EXECUTABLE", "551efe36-f3db-8306-8c00-03a6341fbc2c", "c3560c854fa9f239"),
    ("estate",     "THE ESTATE",     "551efe0f-3ada-8307-8c00-016018671cf9", "3dfd27daa9cd4739"),
    ("proof",      "THE PROOF",      "551efeeb-8b72-8308-8c00-033b9c81a8d1", "30455c39d566b366"),
    ("room",       "THE ROOM",       "551efe29-a17d-8309-8c00-001b7eccc040", "8d0c9df68221a50d"),
    ("dna",        "THE DNA",        "551efe93-4615-830a-8c00-0260d90ca893", "64707cb54f84a6ef"),
    ("door",       "THE DOOR",       "551efeb0-1cf2-830b-8c00-0085b36d8c67", "c3484577c7cf177f"),
]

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
    s = "DECODE · ONE IDENTIFIER, A REGISTRY INSIDE"
    d.text((W - 40 - tw(F_CHROME, s), 26), s, font=F_CHROME, fill=MUTED)
    d.line([(40, 56), (W - 40, 56)], fill=RULE, width=1)
    d.line([(40, 664), (W - 40, 664)], fill=RULE, width=1)
    d.text((40, 684), "identifiers dereferenced from docs/PAGE-UUID.md · all PROVISIONAL", font=F_CHROME, fill=MUTED)
    s2 = "frame %d/%d" % (idx + 1, NFRAMES)
    d.text((W - 40 - tw(F_CHROME, s2), 684), s2, font=F_CHROME, fill=MUTED)

def beat_title(d, s):
    d.polygon(hexpts(52, 100, 7), fill=FAINT)
    d.text((70, 88), s, font=F_TITLE, fill=INK)

def prov_chip(d, cx, y):
    s = "PROVISIONAL"
    w = tw(F_TINY, s) + 28
    d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + 30], radius=6, outline=MUTED)
    ctext(d, cx, y + 8, s, F_TINY, MUTED)

# ---------- beat 1: the hand-off ----------
def beat1(d, u, fr):
    beat_title(d, "1 · THE PAGE NAMES ITSELF")
    # page card, left
    px0, py0, px1, py1 = 120, 210, 700, 470
    d.rounded_rectangle([px0, py0, px1, py1], radius=10, fill=PANEL, outline=EMERALD, width=2)
    d.text((px0 + 28, py0 + 24), "build.somacosf.com", font=F_SUM, fill=INK)
    d.text((px0 + 28, py0 + 66), "the estate, on one page", font=F_BODY, fill=MUTED)
    d.text((px0 + 28, py0 + 128), "page title UUID", font=F_TINY, fill=MUTED)
    d.text((px0 + 28, py0 + 152), PAGE_UUID, font=F_UUID, fill=TXEM)
    prov_chip(d, px0 + 110, py0 + 196)
    # prompt card slides in from the right
    sx = 1300 - 540 * smooth((u - 0.25) / 0.5)
    qx0, qy0, qx1, qy1 = sx, 250, sx + 420, 430
    d.rounded_rectangle([qx0, qy0, qx1, qy1], radius=10, fill=PANEL2, outline=GOLD, width=2)
    ctext(d, (qx0 + qx1) / 2, qy0 + 30, "GIVE THIS PROMPT", F_BODY, INK)
    ctext(d, (qx0 + qx1) / 2, qy0 + 62, "TO YOUR AGENT", F_BODY, INK)
    ctext(d, (qx0 + qx1) / 2, qy0 + 108, "the decode rules travel with it", F_TINY, MUTED)
    if u > 0.8:
        ctext(d, W / 2, 560, "this page carries a title UUID", F_BODY, TXEM)

# ---------- beat 2: K0 decode ----------
FIELDS = [("type", 12), ("namespace", 12), ("placement", 24), ("version", 4),
          ("fractal", 12), ("variant", 2), ("provenance", 4), ("sig", 16), ("tail", 42)]
def beat2(d, u, fr):
    beat_title(d, "2 · DECODE IS LOCAL")
    ctext(d, W / 2, 190, PAGE_UUID, F_BODY, TXEM)
    x0, x1, y0, hh = 90, 1190, 300, 76
    total_w = x1 - x0; x = x0
    for i, (name, bits) in enumerate(FIELDS):
        w = total_w * bits / 128
        a = clamp01((u - 0.08 - i * 0.07) / 0.14)
        if a > 0 and w * a > 3:
            d.rectangle([x, y0, x + w * a - 2, y0 + hh], fill=PANEL if i % 2 == 0 else PANEL2, outline=RULE)
            if a > 0.9 and w > 52:
                ctext(d, x + w / 2, y0 + 16, name, F_TINY, MUTED)
                ctext(d, x + w / 2, y0 + 42, str(bits), F_SMALL, INK)
            elif a > 0.9:
                ctext(d, x + w / 2, y0 + 28, str(bits), F_TINY, INK)
        x += w
    if u > 0.45:
        ctext(d, W / 2, 424, "type · namespace · placement · fractal · sig", F_BODY, INK)
    if u > 0.66:
        ctext(d, W / 2, 492, "decode is knowing; it is not resolution", F_BODY, MUTED)
    if u > 0.82:
        ctext(d, W / 2, 540, "the registry issues, never resolves", F_BODY, TXEM)

# ---------- beat 3: the unfold (carrying) ----------
def registry_rows(d, u, bud=True):
    y = 268; rh = 31
    for i, (sid, title, uuid, sha) in enumerate(SECTIONS):
        if bud and u <= 0.06 + i * 0.075: continue
        newest = bud and u <= 0.06 + i * 0.075 + 0.09
        if newest: d.polygon(hexpts(96, y + 11, 7), fill=GOLD)
        d.text((116, y), "gen %d" % (i + 1), font=F_TINY, fill=MUTED)
        d.text((196, y), title, font=F_SMALL, fill=INK)
        d.text((470, y + 1), uuid, font=F_UUID_S, fill=TXEM if newest else MUTED)
        y += rh
def beat3(d, u, fr):
    beat_title(d, "3 · ONE IDENTIFIER, A REGISTRY INSIDE")
    ctext(d, W / 2, 168, "page " + PAGE_UUID, F_SMALL, TXEM)
    prov_chip(d, W / 2, 200)
    registry_rows(d, u)
    if u > 0.9:
        ctext(d, W / 2, 622, "each section carries a child UUID · child of the title, capped by the title", F_SMALL, MUTED)

# ---------- beat 4: the walk ----------
def beat4(d, u, fr):
    beat_title(d, "4 · GLOSS FIRST, RECEIPT SECOND")
    cur = min(10, int(u * 12))
    y = 210; rh = 33
    for i, (sid, title, uuid, sha) in enumerate(SECTIONS):
        if i == cur:
            d.rounded_rectangle([86, y - 5, 560, y + 24], radius=6, outline=GOLD, width=2)
        d.text((104, y), "gen %d" % (i + 1), font=F_TINY, fill=MUTED)
        d.text((184, y), title, font=F_SMALL, fill=GOLD if i == cur else INK)
        y += rh
    sid, title, uuid, sha = SECTIONS[cur]
    px0, py0, px1, py1 = 640, 236, 1210, 520
    d.rounded_rectangle([px0, py0, px1, py1], radius=10, fill=PANEL, outline=EMERALD, width=2)
    d.text((px0 + 26, py0 + 22), "GLOSS", font=F_TINY, fill=MUTED)
    d.text((px0 + 26, py0 + 48), title, font=F_SUM, fill=INK)
    d.text((px0 + 26, py0 + 108), "child UUID", font=F_TINY, fill=MUTED)
    d.text((px0 + 26, py0 + 132), uuid, font=F_UUID_S, fill=MUTED)
    d.text((px0 + 26, py0 + 178), "RECEIPT", font=F_TINY, fill=GOLD)
    d.text((px0 + 26, py0 + 202), "content sha256 " + sha + "…", font=F_UUID_S, fill=GOLD)
    d.text((px0 + 26, py0 + 238), "tail commits to the page UUID as parent", font=F_TINY, fill=MUTED)
    if u > 0.8:
        ctext(d, W / 2, 596, "T1 parity 1,200 / 1,200 · T5 201,152 mints, 0 collisions", F_SMALL, MUTED)

# ---------- beat 5: the return ----------
def beat5(d, u, fr):
    beat_title(d, "5 · THE PAGE YOU ARE READING")
    px0, py0, px1, py1 = 290, 190, 990, 400
    a = smooth((u - 0.05) / 0.4)
    d.rounded_rectangle([px0, py0, px1, py1], radius=10, fill=PANEL, outline=EMERALD, width=2)
    ctext(d, W / 2, py0 + 28, "build.somacosf.com", F_SUM, INK)
    ctext(d, W / 2, py0 + 84, "page title UUID, re-seated", F_TINY, MUTED)
    if a > 0.3:
        ctext(d, W / 2, py0 + 116, PAGE_UUID, F_UUID, TXEM)
    prov_chip(d, W / 2, py0 + 158)
    if u > 0.55:
        ctext(d, W / 2, 470, "hand any agent the prompt; it can rebuild this page's map", F_BODY, INK)
    if u > 0.72:
        ctext(d, W / 2, 516, "every identifier on this page is PROVISIONAL", F_BODY, MUTED)
    if u > 0.88:
        ctext(d, W / 2, 574, "IDENTITY IS INFRASTRUCTURE", F_BODY, GOLD)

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
