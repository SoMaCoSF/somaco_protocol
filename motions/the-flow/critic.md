<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: critic.md
description: Critic ledger for the-flow motion: rounds, frames pulled, ranked problems, verdicts, and the measured bar from ffprobe.
project_id: SOMACO-PROTOCOL-REPO
category: motion
tags: [critic, the-flow, somaco-protocol]
created: 2026-11-29
version: 0.1.0
-->

# CRITIC LEDGER — the-flow

Spec: `../BEATS.md` section 1. Renderer: `render.py` (PIL, deterministic,
adapted from `~/workspace/gyst-foundations/render.py`).

## Round 1 — frames f030, f090, f150, f210, f270, f299

Ranked problems:
1. COLLISION (beat 3, f150): the "CEILING (carried by the identity)" label
   at x=240 ran under the request bar's overshoot box (x 330..410) and the
   strike line crossed the label text.
2. MINOR (beat 2, f090): the still-assembling tail segment reads as an
   empty outlined box. Accepted as designed: it is the segment mid-fill,
   its bit count lands when the fill completes, and the running sum below
   the bar carries the state honestly.

Fix: ceiling label moved right of the line end to (632, ceil_y-30).
Verdict: one more pass.

## Round 2 — frames f150, f175 (beat 3 at both text gates)

Ranked problems:
1. COLLISION (beat 3, f175, u=0.92): the second verdict line "does not
   proceed" (y 328..345, x 180..~430) sat over the overshoot box
   (x 330..410, y 330..380); the strike line crossed the text. Round 1's
   mid-frame at u=0.5 could not show it because the verdict text gates at
   u>0.58. Lesson: progressive-reveal beats are verified at their late
   gate, not only mid-beat.

Fix: verdict block shifted left to x=140; line 2 now ends at x~303, clear
of the box at x>=330, and line 1 clears the box top by 21px.
Verdict: one more pass.

## Round 3 — frames f175 (fix verify), f055 (contrast fix verify)

Fix verified: beat 3 clean at both gates; ceiling label, struck box,
attenuation steps and caption all separated.

Contrast measurement (WCAG ratio against PAPER (11,14,13), computed):
INK 12.7:1 · MUTED 6.19:1 · GOLD 8.02:1 · EMERALD (46,125,95) 3.89:1.
EMERALD failed the 4.5:1 text floor where it carried text (settled station
numbers, beat 1 closing line). Fix: TXEM (88,175,138) at 7.31:1 now carries
all emerald text; EMERALD remains geometry only (bar fill, outlines).
f055 confirms the closing line legible in the same emerald family.

Verdict: SHIP.

## Measured bar (ffprobe, final encode from final frames)

- the-flow.mp4: duration 25.000 s exact · 1280x720 · h264 · yuv420p ·
  12 fps · 221,125 bytes.
- the-flow.gif: duration 25.000 s exact · 640x360 · 12 fps · palette pass ·
  702,300 bytes (under the 8 MB line).
- Text contrast: every text color >= 4.5:1 (INK 12.7, GOLD 8.02, TXEM 7.31,
  MUTED 6.19).
- Claims on card trace to BEATS.md facts sources: five stations and ledger
  figures (280 records, chain 1680/0) from the build record; field layout
  from protocol-core.md; the one minted-identifier state shown is labeled
  PROVISIONAL on card.
