#!/usr/bin/env python3
"""
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: gen_plates.py
description: Generator for the somaco_protocol SVG plates (Arm 6, infographics).
  Hand-authored SVG via computed geometry: semantic-role constants, 4px grid,
  single-pass escaper, gold restricted to one focal element per plate.
  Re-run: python3 gen_plates.py  (writes the four plates beside this script)
project_id: SOMACO-PROTOCOL-REPO
category: graphics
tags: [svg, infographic, imbuuid, plates]
created: 2026-11-29
version: 0.1.0
"""
import math, os, random, re

OUT = os.path.dirname(os.path.abspath(__file__))

# Semantic roles (estate palette per brief; diagram-studio discipline)
BG      = "#0b0e0d"   # dark matte canvas
SURFACE = "#141815"   # card fill
SURFACE2= "#181d19"   # lower-emphasis fill
INK     = "#ccd3cc"   # primary text
MUTED   = "#8b948b"   # secondary text
FAINT   = "#5d665d"   # tertiary text, faint geometry
LINE    = "#232a24"   # hairline borders
EMERALD = "#2e7d5f"   # accent structure
EM_DIM  = "#1d4d3a"   # emerald, dimmed
GOLD    = "#C9A227"   # LIVE / PROVEN / FOCAL only, one element per plate
DARKTXT = "#0b0e0d"   # text on gold

MONO = "ui-monospace, 'IBM Plex Mono', Menlo, Consolas, monospace"

def esc(s):
    # single-pass escaper; never pre-encode (skill lesson)
    return re.sub(r"&(?!#\d+;)", "&#38;", str(s)).replace("<", "&#60;").replace(">", "&#62;")

def T(x, y, s, size=12, fill=INK, anchor="start", ls=None, weight=None, opacity=None):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    l = f' letter-spacing="{ls}"' if ls else ""
    w = f' font-weight="{weight}"' if weight else ""
    o = f' opacity="{opacity}"' if opacity else ""
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" '
            f'fill="{fill}"{a}{l}{w}{o}>{esc(s)}</text>')

def R(x, y, w, h, fill="none", stroke=None, sw=1, rx=0, dash=None, opacity=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' opacity="{opacity}"' if opacity else ""
    r = f' rx="{rx}"' if rx else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{s}{d}{o}{r}/>'

def L(x1, y1, x2, y2, stroke=LINE, sw=1, dash=None, opacity=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' opacity="{opacity}"' if opacity else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}{o}/>'

def P(points, fill="none", stroke=None, sw=1, dash=None, opacity=None):
    pts = " ".join(f"{px},{py}" for px, py in points)
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' opacity="{opacity}"' if opacity else ""
    return f'<polygon points="{pts}" fill="{fill}"{s}{d}{o}/>'

def C(cx, cy, r, fill=FAINT, opacity=None):
    o = f' opacity="{opacity}"' if opacity else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{o}/>'

def hexpts(cx, cy, r):
    # pointy-top hexagon vertices
    return [(round(cx + r * math.sin(math.radians(60 * i))),
             round(cy - r * math.cos(math.radians(60 * i)))) for i in range(6)]

def arrow(x, y, color=EMERALD, s=8):
    # right-pointing arrowhead polygon centred on (x, y)
    return P([(x - s, y - s), (x + s, y), (x - s, y + s)], fill=color)

def chrome(title, sub, w):
    """Shared plate header: eyebrow, title, gloss line, hairline."""
    e = []
    e.append(R(0, 0, w, 4000, fill=BG))  # canvas, clipped by viewBox
    e.append(T(64, 52, "SOMACO PROTOCOL &#183; IMBUUID", 11, MUTED, ls="0.18em"))
    e.append(T(64, 92, title, 26, INK, weight="bold"))
    e.append(T(64, 120, sub, 13, MUTED))
    e.append(L(64, 140, w - 64, 140, LINE, 1))
    return e

def footer(lines, w, y):
    e = [L(64, y, w - 64, y, LINE, 1)]
    for i, (txt, col) in enumerate(lines):
        e.append(T(64, y + 28 + i * 20, txt, 10.5, col))
    return e

def svg(w, h, body):
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">\n' + "\n".join(body) + "\n</svg>\n")

def write(name, text):
    path = os.path.join(OUT, name)
    with open(path, "w") as f:
        f.write(text)
    print("wrote", name, len(text), "bytes")

# ---------------------------------------------------------------- plate 1
def plate_anatomy():
    W, H = 1440, 712
    e = chrome("UUID ANATOMY &#183; 128 BITS, NINE FIELDS",
               "The identifier carries its own facts: type, domain and placement are the value, not metadata beside it.", W)
    # field table: (name, bits, gloss)
    fields = [
        ("TYPE",       12, "the class of the thing"),
        ("NAMESPACE",  12, "the world it belongs to"),
        ("TS / COORDS",24, "when issued; in the hex dialect, where it sits"),
        ("VERSION",     4, "the value 8: the UUIDv8 frame"),
        ("FRACTAL",    12, "depth + domain + generation: placement in the hierarchy"),
        ("VARIANT",     2, "the RFC variant bits"),
        ("PROVENANCE",  4, "which authority path minted it"),
        ("SIG",        16, "a graded signal value, carried in the identifier"),
        ("TAIL",       42, "derived from the record by hash, never drawn at random"),
    ]
    x0, y0, bh = 80, 216, 96
    scale = 10  # px per bit; bar spans 1280
    # above-tier labels for the narrow fields (atlas lesson: plan tiers first)
    offsets, acc = [], x0
    for name, bits, _ in fields:
        offsets.append((acc, bits * scale))  # (x_px, width_px)
        acc += bits * scale
    pos = {name: (offsets[i][0], offsets[i][1]) for i, (name, _, _) in enumerate(fields)}
    # VERSION label (tier 1), VARIANT (tier 2, higher), PROVENANCE (tier 1)
    vx, vw = pos["VERSION"]
    e.append(T(vx + vw // 2, 176, "VERSION &#183; 4", 10.5, MUTED, anchor="middle"))
    e.append(L(vx + vw // 2, 184, vx + vw // 2, 212, FAINT, 1))
    ax, aw = pos["VARIANT"]
    e.append(T(ax + aw // 2, 156, "VARIANT &#183; 2", 10.5, MUTED, anchor="middle"))
    e.append(L(ax + aw // 2, 164, ax + aw // 2, 212, FAINT, 1))
    px, pw = pos["PROVENANCE"]
    e.append(T(px + pw // 2, 176, "PROVENANCE &#183; 4", 10.5, MUTED, anchor="middle"))
    e.append(L(px + pw // 2, 184, px + pw // 2, 212, FAINT, 1))
    # segments
    for i, (name, bits, _) in enumerate(fields):
        x, wpx = offsets[i]
        if name == "SIG":  # the one gold focal: the signal field
            e.append(R(x, y0, wpx, bh, fill=GOLD, stroke=GOLD, sw=1))
            e.append(T(x + wpx // 2, y0 + 40, "SIG", 15, DARKTXT, anchor="middle", weight="bold"))
            e.append(T(x + wpx // 2, y0 + 64, "16 BITS", 10.5, DARKTXT, anchor="middle"))
            continue
        e.append(R(x, y0, wpx, bh, fill=SURFACE, stroke=LINE, sw=1))
        if name in ("VERSION", "VARIANT", "PROVENANCE"):
            if name == "VERSION":
                e.append(T(x + wpx // 2, y0 + 56, "8", 20, INK, anchor="middle", weight="bold"))
            continue
        e.append(T(x + wpx // 2, y0 + 40, name, 13, INK, anchor="middle", weight="bold"))
        if name == "FRACTAL":
            # sub-split: depth 4 / domain 4 / generation 4, 40px each
            for j, sub in enumerate(("DEP 4", "DOM 4", "GEN 4")):
                sx = x + j * 40
                e.append(R(sx, y0 + 56, 40, 28, fill=SURFACE2, stroke=LINE, sw=1))
                e.append(T(sx + 20, y0 + 74, sub, 9, MUTED, anchor="middle"))
        else:
            e.append(T(x + wpx // 2, y0 + 68, f"{bits} BITS", 10.5, MUTED, anchor="middle"))
    # bit axis under the bar
    ay = y0 + bh
    bounds = [0]
    for _, bits, _ in fields:
        bounds.append(bounds[-1] + bits)
    for b in bounds:
        x = x0 + b * scale
        e.append(L(x, ay, x, ay + 8, FAINT, 1))
        e.append(T(x, ay + 28, str(b), 9.5, FAINT, anchor="middle"))
    e.append(T(x0 + 1280, ay + 48, "BIT OFFSET", 9.5, FAINT, anchor="end", ls="0.12em"))
    # gloss columns
    gy = 420
    e.append(T(80, gy, "WHAT EACH FIELD CARRIES", 11, EMERALD, ls="0.14em"))
    rows_l = fields[:5]
    rows_r = fields[5:]
    for i, (name, bits, gloss) in enumerate(rows_l):
        y = gy + 32 + i * 28
        e.append(T(80, y, f"{name}", 11.5, INK))
        e.append(T(248, y, gloss, 11.5, MUTED))
    for i, (name, bits, gloss) in enumerate(rows_r):
        y = gy + 32 + i * 28
        e.append(T(760, y, f"{name}", 11.5, INK))
        e.append(T(928, y, gloss, 11.5, MUTED))
    e += footer([
        ("EVERY IDENTIFIER IS CONST + RAND &#183; CONST IS THE HIERARCHY ADDRESS &#183; RAND IS DERIVED INSTANCE ENTROPY, NEVER RANDOM NOISE", MUTED),
        ("ADDRESS SPACE 2^116 VALUES ACROSS 2^24 CLASSES &#183; PROOFS: T1 PARITY 1,200 / 1,200 &#183; T5 201,152 MINTS, 0 COLLISIONS, 0 DECODE FAILURES", MUTED),
        ("SOURCE: PROTOCOL-CORE EXTRACTION FROM SUBSTRATE SOURCE + GYST FOUNDATIONS FACTS &#183; ALL IDENTITIES PROVISIONAL", FAINT),
    ], W, 620)
    write("uuid-anatomy.svg", svg(W, H, e))

# ---------------------------------------------------------------- plate 2
def plate_flow():
    W, H = 1440, 736
    e = chrome("THE FLOW &#183; FIVE STATIONS, ONE CHAIN",
               "Every thing in the estate travels the same five stations. Nothing exits without a receipt.", W)
    stations = [
        ("STATION 1", "RECORD",        ["a thing enters as a", "record: an element, a", "place, a task, a signal"]),
        ("STATION 2", "TYPED IDENTITY",["the record receives an", "IMBUUID: type, domain", "and placement committed"]),
        ("STATION 3", "GATE",          ["capability is checked", "against the ceiling the", "identity carries"]),
        ("STATION 4", "WITNESS",       ["the act is witnessed and", "written to an append-only", "ledger, hash-linked"]),
        ("STATION 5", "SURFACE",       ["the thing appears where", "people work; its receipt", "travels with it"]),
    ]
    bw, bh, gap, y0 = 224, 148, 32, 184
    xs = [96 + i * (bw + gap) for i in range(5)]
    for i, (num, name, gloss) in enumerate(stations):
        x = xs[i]
        focal = (name == "WITNESS")  # the one gold element: the witness station
        e.append(R(x, y0, bw, bh, fill=SURFACE, stroke=GOLD if focal else LINE, sw=2 if focal else 1, rx=4))
        e.append(T(x + 16, y0 + 28, num, 10, GOLD if focal else EMERALD, ls="0.14em"))
        e.append(T(x + 16, y0 + 56, name, 15, INK, weight="bold"))
        for j, line in enumerate(gloss):
            e.append(T(x + 16, y0 + 84 + j * 20, line, 11, MUTED))
        if i < 4:
            e.append(arrow(x + bw + gap // 2, y0 + bh // 2))
    # drops from each station to its receipt
    ry = 440
    for x in xs:
        e.append(L(x + bw // 2, y0 + bh, x + bw // 2, ry, FAINT, 1, dash="4 4"))
    # receipt chain row
    for i, x in enumerate(xs):
        e.append(R(x, ry, bw, 96, fill=SURFACE2, stroke=LINE, sw=1, rx=4))
        e.append(T(x + 16, ry + 28, f"RECEIPT R{i+1}", 11.5, INK, weight="bold"))
        e.append(T(x + 16, ry + 52, "record + status + grade", 10.5, MUTED))
        e.append(T(x + 16, ry + 76, "hash of its canonical form", 10.5, MUTED))
        if i < 4:
            e.append(arrow(x + bw + gap // 2, ry + 48, color=MUTED))
            e.append(T(x + bw + gap // 2, ry + 32, "prev", 9.5, FAINT, anchor="middle"))
    e.append(T(96, ry + 140, "EACH RECORD LINKS TO THE RAW LINE BEFORE IT BY SHA-256 &#183; THE CHAIN IS THE RECEIPT", 11, MUTED))
    e.append(T(96, ry + 168, "PARKED AND REJECTED RECORDS STAY IN THE CHAIN, UNEDITED &#183; A LEDGER THAT KEEPS ONLY ITS WINS IS A BROCHURE", 11, MUTED))
    e += footer([
        ("MEASURED: THE DELIVERY LEDGER &#183; 280 RECORDS &#183; VERIFIER CHAIN 280 / HASH 280 / UUID 840 / UNIQUE 280 &#183; PASS 1680, FAIL 0", MUTED),
        ("SOURCE: BUILD PAGE SECTION 02 + ARM 5 LEDGER VERIFICATION, RE-RUN 2026-11-29 &#183; ALL IDENTITIES PROVISIONAL", FAINT),
    ], W, 656)
    write("the-flow.svg", svg(W, H, e))

# ---------------------------------------------------------------- plate 3
def plate_fractal():
    W, H = 1440, 936
    e = chrome("THE CREST &#183; UUID-128 AS CRYSTAL",
               "Fractal bands 3 / 6 / 9 / 12. Zoom is subdivision: descent into the work, not magnification.", W)
    cx, cy = 348, 396
    # dither field: deterministic dots in the outer annulus, seeded fixed
    rng = random.Random(128)
    dots = []
    while len(dots) < 140:
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(196, 232)
        dx, dy = cx + r * math.cos(a), cy + r * math.sin(a)
        dots.append(C(round(dx), round(dy), 2, FAINT, opacity="0.8"))
    e += dots
    # concentric crystal rings (bands), core is the one gold element
    for r, col, swd in [(240, EMERALD, 2), (180, EM_DIM, 2), (120, EMERALD, 1), (64, EM_DIM, 1)]:
        e.append(P(hexpts(cx, cy, r), fill="none", stroke=col, sw=swd))
    e.append(P(hexpts(cx, cy, 28), fill=GOLD, stroke=GOLD, sw=1))
    e.append(T(cx, cy + 104, "CORE", 10, MUTED, anchor="middle", ls="0.14em"))
    # ring labels with leaders on the right of the crystal
    ring_labels = [(240, "OUTER RING"),
                   (180, "BAND RING"),
                   (120, "INNER RING"),
                   (64,  "CORE RING")]
    for i, (r, lab) in enumerate(ring_labels):
        vx, vy = hexpts(cx, cy, r)[1]  # right-upper vertex area
        ly = 216 + i * 48
        e.append(L(vx, vy, 620, ly - 4, FAINT, 1))
        e.append(T(628, ly, lab, 10.5, MUTED))
    # band rows, right column
    bands = [
        ("BAND 3",  "TYPE",       "the class of the thing, read off the value"),
        ("BAND 6",  "DEPTH",      "placement inside the hierarchy"),
        ("BAND 9",  "CEILING",    "capability committed to the identity; children narrower, never wider"),
        ("BAND 12", "PROVENANCE", "which authority path minted it"),
    ]
    bx, by, bw2 = 720, 184, 656
    for i, (band, name, gloss) in enumerate(bands):
        y = by + i * 104
        e.append(R(bx, y, bw2, 88, fill=SURFACE, stroke=LINE, sw=1, rx=4))
        e.append(T(bx + 20, y + 32, band, 10.5, EMERALD, ls="0.14em"))
        e.append(T(bx + 108, y + 33, name, 15, INK, weight="bold"))
        # gloss may need two lines for BAND 9
        if len(gloss) > 62:
            e.append(T(bx + 20, y + 58, "capability committed to the identity;", 11, MUTED))
            e.append(T(bx + 20, y + 76, "children narrower, never wider", 11, MUTED))
        else:
            e.append(T(bx + 20, y + 62, gloss, 11, MUTED))
    e.append(T(720, 628, "DITHER FIELD SEEDED BY THE IDENTITY: THE SAME VALUE RENDERS THE SAME SURFACE", 10.5, FAINT))
    # descent strip
    dy = 700
    e.append(L(64, 664, W - 64, 664, LINE, 1))
    e.append(T(64, 692, "DITHER-ZOOM DESCENT", 11, EMERALD, ls="0.14em"))
    def cluster(x, y, r, depth):
        pts = [P(hexpts(x, y, r), fill=SURFACE, stroke=EMERALD, sw=1)]
        if depth >= 1:
            for k in range(6):
                a = math.radians(60 * k + 30)
                hx, hy = x + (r * 0.92) * math.cos(a), y + (r * 0.92) * math.sin(a)
                pts.append(P(hexpts(round(hx), round(hy), r // 2), fill="none", stroke=EM_DIM, sw=1))
                if depth >= 2:
                    pts.append(P(hexpts(round(hx), round(hy), r // 4), fill="none", stroke=FAINT, sw=1))
            pts.append(P(hexpts(x, y, r // 2), fill="none", stroke=EM_DIM, sw=1))
            if depth >= 2:
                pts.append(P(hexpts(x, y, r // 4), fill="none", stroke=FAINT, sw=1))
        return pts
    e += cluster(180, dy + 44, 52, 0)
    e.append(T(180, dy + 124, "DEPTH 0", 10.5, MUTED, anchor="middle"))
    e.append(arrow(420, dy + 44, color=MUTED))
    e += cluster(660, dy + 44, 52, 1)
    e.append(T(660, dy + 124, "DEPTH 1 &#183; A HEX IN EVERY CELL", 10.5, MUTED, anchor="middle"))
    e.append(arrow(900, dy + 44, color=MUTED))
    e += cluster(1140, dy + 44, 52, 2)
    e.append(T(1140, dy + 124, "DEPTH 2 &#183; DESCENT CONTINUES", 10.5, MUTED, anchor="middle"))
    e += footer([
        ("BAND NAMES TYPE / DEPTH / CEILING / PROVENANCE AS DRAWN ON THE FRACTAL-UUID PLATE (SOM-DOC-10815) &#183; CREST LAW: UUID-128 AS CRYSTAL, BANDS 3/6/9/12", MUTED),
        ("DENSITY IS A STATISTIC OF THE VALUE, NOT A PICTURE OF PHYSICAL SPACE &#183; ALL IDENTITIES PROVISIONAL", FAINT),
    ], W, 856)
    write("fractal-bands.svg", svg(W, H, e))

# ---------------------------------------------------------------- plate 4
def plate_tree():
    W, H = 1440, 896
    e = chrome("THE PAGE, ENCODED &#183; ONE UUID, ELEVEN CHILDREN",
               "Minted values drawn in full: the page UUID, eleven child UUIDs, every child tail a hash commitment to the parent.", W)
    # Minted registry, dereferenced from docs/PAGE-UUID.md section 5 (all PROVISIONAL).
    PAGE_UUID = "551efea8-49e0-8200-8c00-0275da8b7094"
    PAGE_SHA = "4e5c76272fc6c6793d063856e5adfe3868e77625852980af911a8af87533aa20"
    # root: the page node (gold = the page is LIVE; the one gold element)
    rcx, rcy = 720, 224
    e.append(P([(rcx - 190, rcy - 58), (rcx + 190, rcy - 58), (rcx + 252, rcy),
                (rcx + 190, rcy + 58), (rcx - 190, rcy + 58), (rcx - 252, rcy)],
               fill=SURFACE, stroke=GOLD, sw=2))
    e.append(T(rcx, rcy - 36, "THE PAGE &#183; PAGE:BUILD/INDEX", 11, GOLD, anchor="middle", ls="0.16em"))
    e.append(T(rcx, rcy - 12, "build.somacosf.com", 15, INK, anchor="middle", weight="bold"))
    e.append(T(rcx, rcy + 12, PAGE_UUID, 13, INK, anchor="middle"))
    e.append(T(rcx, rcy + 32, "PROVISIONAL &#183; TYPE 0x551 &#183; DEPTH 2 &#183; GEN 0", 9, MUTED, anchor="middle"))
    e.append(T(rcx, rcy + 50, "CONTENT SHA256 " + PAGE_SHA[:12] + "&#8230;", 7.5, FAINT, anchor="middle"))
    # (name, child UUID, content sha256) per docs/PAGE-UUID.md section 5; all PROVISIONAL.
    # Generation = index + 1, carried in the UUID itself (the 830N group).
    sections = [
        ("PREMISE",   "551efe63-a5b9-8301-8c00-0236babb70f2", "95e5de6e9551c676c0665b57009bd6ab8e2448e6db8a612488aae4ce8d5435ca"),
        ("FLOW",      "551efec3-5fdd-8302-8c00-0219d39643d9", "e2250176268f02cf0758120c5e37077ed7e97394ff6b40dd64203d8d6c4d7434"),
        ("SCHEMA",    "551efe27-1fdb-8303-8c00-02b0f06a45de", "be5fa653ab676f1fae21aa05f05bf382a8efe94fe90f685de622b4497ceb05c7"),
        ("MATH",      "551efe40-dbc5-8304-8c00-0152d88abf05", "487c4d263df7bd5435149ee525fd05411e75fdb94729a74e5746463f62598f6e"),
        ("OMARCHY",   "551efed6-1f86-8305-8c00-0292a8cc1c84", "f04ad3a8ddffd35304882ee9f9cf91c29885b84371e50a8e34f8c3ff463aafaf"),
        ("EXECUTABLE","551efe36-f3db-8306-8c00-03a6341fbc2c", "c3560c854fa9f239a10eaae75b7c3d74bebe74f13eb121ca499fae766c8c0270"),
        ("ESTATE",    "551efe0f-3ada-8307-8c00-016018671cf9", "3dfd27daa9cd473986d5254f35bd614471681604c0d1d4e58021faee319b4adf"),
        ("PROOF",     "551efeeb-8b72-8308-8c00-033b9c81a8d1", "30455c39d566b3668a23ed32abf7c9a764df77a3e9bcc962f77dd681e0c49a66"),
        ("ROOM",      "551efe29-a17d-8309-8c00-001b7eccc040", "8d0c9df68221a50d8b9729b8ab2f5adc0ade69081b8076b365e919eec8620109"),
        ("DNA",       "551efe93-4615-830a-8c00-0260d90ca893", "64707cb54f84a6ef81a79545593d0b0e5e821278fed2878636e3db4ad2226ae5"),
        ("DOOR",      "551efeb0-1cf2-830b-8c00-0085b36d8c67", "c3484577c7cf177f95635216091d28f839a85cca7fee174b7fd377bd5ee9981b"),
    ]
    cols, pitch, cw = 11, 120, 104
    x_start = 68
    centers = [x_start + i * pitch + cw // 2 for i in range(cols)]
    spine_y, child_y = 336, 384
    e.append(L(rcx, rcy + 58, rcx, spine_y, FAINT, 1))
    e.append(L(centers[0], spine_y, centers[-1], spine_y, FAINT, 1))
    for i, (name, uuid, sha) in enumerate(sections):
        x = x_start + i * pitch
        c = centers[i]
        e.append(L(c, spine_y, c, child_y, FAINT, 1))
        e.append(R(x, child_y, cw, 140, fill=SURFACE, stroke=LINE, sw=1, rx=4))
        e.append(T(c, child_y + 24, f"{i+1:02d}", 10, EMERALD, anchor="middle", ls="0.1em"))
        e.append(T(c, child_y + 46, name, 11, INK, anchor="middle", weight="bold"))
        # UUID split at the group boundary: 551efeXX-XXXX-830N / 8c00-XXXXXXXXXXXX
        e.append(T(c, child_y + 68, uuid[:18], 8.5, INK, anchor="middle"))
        e.append(T(c, child_y + 84, uuid[19:], 8.5, INK, anchor="middle"))
        e.append(T(c, child_y + 106, "SHA256 " + sha[:12] + "&#8230;", 7, FAINT, anchor="middle"))
        e.append(T(c, child_y + 126, f"GEN {i+1} &#183; PROVISIONAL", 7.5, FAINT, anchor="middle", ls="0.04em"))
        # records beneath each child: three small ticks
        for j in range(3):
            e.append(R(c - 28, child_y + 154 + j * 13, 56, 7, fill=SURFACE2, stroke=LINE, sw=1))
    e.append(T(720, 612, "BENEATH EVERY SECTION: THE RECORDS IT RESOLVES TO &#183; DELIVERIES, RECEIPTS, REGISTRY ENTRIES", 11, MUTED, anchor="middle"))
    e.append(T(720, 636, "DECODE THE TITLE UUID, WALK THE CHILDREN, RESOLVE THE RECORDS: THE PAGE RE-DERIVES ITSELF", 11, MUTED, anchor="middle"))
    # registry band
    by = 692
    e.append(R(64, by, W - 128, 84, fill=SURFACE, stroke=EM_DIM, sw=1, rx=4))
    e.append(T(88, by + 32, "THE REGISTRY ENCODES THE PAGE", 11.5, INK, weight="bold"))
    e.append(T(88, by + 58, "87 RECORDS &#183; SITE 46 (0x550) &#183; LAYER 40 (0x551) &#183; REGISTRY 1 (0x558) &#183; THE LIST NAMES ITSELF &#183; THE REGISTRY ISSUES, NEVER RESOLVES &#183; THIS TREE IN FULL: DOCS/PAGE-UUID.MD SECTION 5", 10.5, MUTED))
    e += footer([
        ("VALUES AS MINTED IN DOCS/PAGE-UUID.MD &#183; VERIFIED IN THE MINT RUN: K0 DECODE RE-EXTRACTED, EVERY TAIL RECOMPUTED, 12 OF 12 EQUAL", INK),
        ("ALL IDENTITIES PROVISIONAL &#183; PRODUCTION MINTING WAITS ON THE FOUNDER'S THREE RULINGS", FAINT),
    ], W, 812)
    write("page-tree.svg", svg(W, H, e))

if __name__ == "__main__":
    plate_anatomy()
    plate_flow()
    plate_fractal()
    plate_tree()
