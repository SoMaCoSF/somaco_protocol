<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: critic.md
description: Critic ledger for the decode motion: rounds, frames pulled, ranked problems, verdicts, and the measured bar from ffprobe.
project_id: SOMACO-PROTOCOL-REPO
category: motion
tags: [critic, decode, somaco-protocol]
created: 2026-11-29
version: 0.1.0
-->

# CRITIC LEDGER — decode

Spec: `../BEATS.md` section 3. Renderer: `render.py` (PIL, deterministic;
same discipline as `../the-flow/render.py`). Every UUID on card is
dereferenced verbatim from `../../docs/PAGE-UUID.md` section 5: the page
UUID `551efea8-49e0-8200-8c00-0275da8b7094` and the eleven section child
UUIDs with their content sha256 prefixes; none invented. All are
PROVISIONAL and labeled so on card (page card, beat 3 header chip, beat
5 card, and the footer line on every frame).

## Round 1 — frames f030, f055, f090, f174, f235, f258, f299

Ranked problems: none at ship severity.
1. MINOR (beat 1, f030): the prompt card is mid-slide at the beat's
   midpoint and crosses the frame edge. Accepted as designed: it is a
   slide-in; f055 confirms it lands fully on frame at (760..1180, 250)
   with its text clear of the page card.
2. MINOR (beat 3, f174): the closing line gates at u>0.90, one frame
   after the last registry row lands. Accepted: the row sequence is
   the beat's argument and the line confirms it, same gating pattern
   as the-flow's progressive reveals (verified at the late gate, f175+,
   in the encoded film).
3. Beat 4 verified at its late gate (f235): the walk ends on gen 11,
   THE DOOR; the panel shows gloss first (section title), then the
   receipt block (child UUID, content sha256 prefix c3484577c7cf177f,
   matching PAGE-UUID.md), cursor row outlined in gold, proofs line
   below (T1 1,200/1,200 · T5 201,152 mints, 0 collisions, both
   CONFIRMED per protocol-core.md).

Contrast measurement (WCAG ratio against PAPER (11,14,13), computed):
INK 12.70:1 · GOLD 8.02:1 · TXEM 7.31:1 · MUTED 6.19:1. EMERALD and
FAINT are geometry only (card outlines, bullets), never text. Every
text color >= 4.5:1, including the 11px registry UUIDs in MUTED/TXEM.

Verdict: SHIP (no renderer change required).

## Measured bar (ffprobe, final encode from final frames)

- decode.mp4: duration 25.000 s exact · 1280x720 · h264 · yuv420p ·
  12 fps · 256,180 bytes.
- decode.gif: duration 25.000 s exact · 640x360 · 12 fps · palette
  pass · 292,500 bytes (under the 8 MB line).
- Claims on card trace to BEATS.md section 3 facts sources:
  PAGE-UUID.md (registry, decode rules, PROVISIONAL status);
  protocol-core.md (K0 decode; decode is not resolution; the registry
  issues, never resolves; T1/T5 at CONFIRMED grades).
