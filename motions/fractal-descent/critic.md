<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: critic.md
description: Critic ledger for the fractal-descent motion: rounds, frames pulled, ranked problems, verdicts, and the measured bar from ffprobe.
project_id: SOMACO-PROTOCOL-REPO
category: motion
tags: [critic, fractal-descent, somaco-protocol]
created: 2026-11-29
version: 0.1.0
-->

# CRITIC LEDGER — fractal-descent

Spec: `../BEATS.md` section 2. Renderer: `render.py` (PIL, deterministic;
same discipline as `../the-flow/render.py`). Dither treatment per
`../../docs/FRACTAL.md`: ordered Bayer order, identity-derived (pure
integer-hash function of cell seed + point index; no random module at
render time). No payload is depicted being decoded from any carrier;
avatar payload survival is UNVERIFIED in FRACTAL.md and the film makes
no such claim.

## Round 1 — frames f036, f108, f207, f252, f324

Ranked problems:
1. COLLISION (beat 3, f207): the band labels 3 / 6 / 9 / 12 all sat at
   the same upper-right arc position (0.88, -0.52 of each ring radius);
   successive rings are only 17px apart, so the labels stacked onto
   each other and the rings, with 3 and 6 nearly illegible.
2. CONTRAST + COLLISION (beat 5, f324): the depth labels shared one
   baseline at cy; "depth 1" was drawn in EMERALD (46,125,95), which
   measures 3.89:1 on PAPER and fails the 4.5:1 text floor (EMERALD is
   geometry only per the-flow's critic); the row of labels read as one
   string rather than three scale names.
3. MINOR (beat 1, f036): narrow variant/provenance segments (2, 4)
   read tight against the fractal segment. Accepted as designed: bit
   counts land when each segment completes, same as the-flow beat 2.

Fixes: band labels spread along the arc at angles -92/-62/-32/-2
degrees, one per ring; depth labels staggered diagonally (each just
above its own hex's right shoulder) and depth 1 moved to TXEM text.
Verdict: one more pass.

## Round 2 — frames f215, f359 (fix verify, late gates)

Fix verified: band labels 3 / 6 / 9 / 12 each legible on their own arc
position, 12 in gold at the right vertex; depth labels read as three
separate scale names in MUTED / TXEM / GOLD, none touching a hex edge.
Beat 3's closing line ("surface-stable: the read is the same at every
scale") lands at f215 inside the chrome; beat 5's full close lands at
f359 with all three scales nested and legible.

Contrast measurement (WCAG ratio against PAPER (11,14,13), computed):
INK 12.70:1 · GOLD 8.02:1 · TXEM 7.31:1 · MUTED 6.19:1 · FAINT 3.25:1
and EMERALD 3.89:1 are geometry only (hex outlines, bullets), never
text. Every text color >= 4.5:1.

Verdict: SHIP.

## Measured bar (ffprobe, final encode from final frames)

- fractal-descent.mp4: duration 30.000 s exact · 1280x720 · h264 ·
  yuv420p · 12 fps · 362,527 bytes.
- fractal-descent.gif: duration 30.000 s exact · 640x360 · 12 fps ·
  palette pass · 358,245 bytes (under the 8 MB line).
- Claims on card trace to BEATS.md section 2 facts sources: fractal 12
  = depth/domain/generation 4+4+4 (protocol-core.md); bands 3/6/9/12
  (crest law); add-only subdivision with parent as frame (GeoHex
  precedent, SOM-DOC-10410); beat 4's counter is the renderer's own
  resolved-cell count for that frame, computed per frame as captioned.
