# Critic ledger — journey-field

Ambient background loop for build.somacosf.com. Beat sheet: BEATS.md.
Facts: docs/MATHS.md, docs/FRACTAL.md, docs/PAGE-UUID.md. Zero text by
design, so the text-contrast bar has no surface; geometry was judged on
containment, legibility at background strength, and gold discipline.

## Round 1 — frames pulled: f000, f043, f130, f216, f302, f380, f410, f431
(contact sheet + f302 full-res), plus a programmatic seam check.

Seam check FAILED as first built: frame rendered at p=1.0 differed from
frame 0 (max channel delta 48, 870 px by f431). Two drivers broke period:
- the crystal's spokes and centre hex were scaled by the bands' return
  master, so they vanished at p=1 but were present at p=0;
- the registry tree's last grandchild bump window ended at p=1.06, still
  near full at p=1.
Ranked problems:
1. SEAM (worst): two non-periodic drivers, above. Fix: spokes/centre are
   rest-state geometry, constant at every phase; tree legs retimed so
   every bump window closes by p=0.96.
2. GEOMETRY: crystal facet dots were placed on circles of ring radius r;
   hex edges sit at apothem 0.866r, so dots spilled past the outline and
   read as scatter around the crystal.
3. GEOMETRY: GeoHex grandchildren spilled outside the parent frame
   (0.655 + 0.345x0.655 + 0.345^2 = 1.0005 > 1) and children overlapped.
4. GOLD DISCIPLINE: ignition flash window ran 0.085 of the cycle (about
   3 s per band, 12 s of gold across the loop) — too present for a
   background. Shortened to 0.055 with a weaker glow pass.
Verdict: one more pass.

## Round 2 — frames pulled: f130, f302, f380 (full-res), seam re-checked.

- Seam: frame at p=1.0 is PIXEL-IDENTICAL to frame 0 (max delta 0, zero
  changed pixels); f431 is also pixel-identical to f000 — the return
  completes inside the final eighth and the loop rests across the seam.
- Facet dots now sit on the ring perimeters; the crystal reads as one
  faceted object (f302).
- GeoHex factors 0.64 / 0.32 (0.64 + 0.32x0.64 + 0.32^2 = 0.947 < 1):
  children and grandchildren strictly inside the parent frame (f302).
- Receipt moment (f380): chip at the fifth station, gold outline and gold
  station ring; the only gold in the frame. Crystal dimming, GeoHex
  children fading, bar still dissolving — the return reads in order.
- Dither field: cells at staggered Bayer resolution, brighter cells
  hash-scattered; nothing about it suggests error diffusion.
Verdict: SHIP.

## Measured bar (ffprobe, final encode from final frames)

- journey-field.mp4: 36.000 s exact · 1280x720 · 12 fps · libx264 crf 20 ·
  yuv420p · 300,190 B
- journey-field.gif: 36.000 s exact · 640x360 · 12 fps · palette pass ·
  756,272 B (under the 8 MB line at full frame rate; no fps cut needed)
- poster.png: frame 0, 1280x720, 8,200 B
- Encoded seam: MP4 frame 431 vs frame 0 mean abs delta 0.023, max 10
  (x264 noise only); GIF carries all 432 frames.
- Background discipline: every frame rendered on #0b0e0d exactly; the
  semi-transparency is the page's CSS opacity at integration time.
