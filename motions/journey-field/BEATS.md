# BEATS — journey-field (ambient background loop)

**Subject:** the journey's maths and builds as one quiet field: fractal crystal,
GeoHex subdivision, identity-seeded dither, the 128-bit frame, the five-station
rail, the registry tree.
**Viewer:** a visitor reading build.somacosf.com. This film sits BEHIND the text
at low CSS opacity. It must never compete with the words.
**End-state:** the page feels alive and deep; nothing in the backdrop asks to be
read. A viewer who stares sees the estate's real geometry, slowly cycling.
**Length:** 36.0 s seamless loop, 432 frames at 12 fps, 1280x720.
**Carrier:** MP4 (libx264 crf 20, yuv420p) + GIF (640w, palette pass, under
8 MB) + poster.png (frame 0). Semi-transparency is the page's CSS opacity;
every frame is rendered on the page's exact background #0b0e0d so the film
blends into the page with no visible rectangle.
**Text budget:** ZERO. No claims, no numbers, no labels. A background carries
no argument, so no card-copy honesty surface exists; the contrast law is met
by having no text at all.
**Facts source:** docs/MATHS.md (the 128-bit frame: type 12, namespace 12,
ts/coords 24, version 4, fractal 12, variant 2, provenance 4, sig 16, tail 42;
sum 128), docs/FRACTAL.md (bands 3/6/9/12; crest facet rings 6/12/18/24 =
2 x depth; the dither is ordered Bayer, a deterministic function of cell
identity, 64 points in strict Bayer rank order; error diffusion appears
nowhere in the estate), docs/PAGE-UUID.md (page record with eleven section
children; sites name pages, pages name sections), the-flow (five stations:
RECORD, TYPED IDENTITY, GATE, WITNESS, SURFACE; gold = the receipt moment).

## Strata (back to front; all dim, geometry carries it)

1. **Dither field** (lower-left patch): a grid of cells, each resolving its
   64 points in strict Bayer rank order, cells staggered by a deterministic
   integer hash of the cell index. Depicts FRACTAL.md's ordered,
   identity-derived dither — never error diffusion.
2. **Hex crystal** (left-centre): four concentric hex rings for bands
   3/6/9/12, facet counts 6/12/18/24 around the rings. Bands ignite in
   sequence (3, then 6, then 9, then 12); the ignition edge flashes gold,
   briefly and sparsely, then settles to dim emerald.
3. **GeoHex field** (centre-right): one parent hex; seven children fade in
   inside it (parent retained as a frame); then each child carries seven of
   its own (49). Add-only growth, ancestors never erased while children live.
4. **Registry tree** (right): one parent hex linked to child hexes, one
   grandchild level. A faint pulse travels a link at a time; the child it
   reaches brightens slightly. Sites name pages, pages name sections.
5. **Field bar** (lower-right): the 128-bit frame as nine segments at true
   relative widths, assembling segment by segment over a constant hairline,
   then dissolving.
6. **Station rail** (top): five faint station hexes on a hairline. One record
   chip travels the rail across the whole loop; at the last station its
   outline flashes gold once (the receipt), then it fades.

## Cycle design (one period, phase p in [0,1))

- p 0.00–0.10 — the opening field: parent hex alone, rail bare, dither at
  zero, crystal dark, bar a hairline, tree at rest. THIS IS THE REST STATE.
- p 0.08–0.50 — ignitions and growth: crystal bands light in sequence;
  GeoHex children fade in; dither threshold sweeps up; the chip departs.
- p 0.45–0.70 — second order: grandchildren (49) fade in; the field bar
  assembles; tree pulses run; dither completes.
- p 0.70–0.88 — the hold: everything present, all dim, slow pulse only.
- p 0.86–0.93 — the chip reaches the last station; one gold receipt flash.
- p 0.88–1.00 — the return: grandchildren and children fade out, dither
  unresolves in reverse rank order, bar dissolves, bands dim, chip gone.
  Every driver is back at its p=0 value at p=1.

## Loop-seam argument

Every visual driver is a function of the phase p alone, built from clamped
smoothstep windows and pulses that are zero at both p=0 and p=1, plus the
constant rest-state geometry (parent hex, rail, hairline, tree at rest)
which is identical at every phase. Discrete states (subdivision levels,
dither resolution, bar assembly, chip position) are all scheduled to return
to their rest values inside the final eighth of the cycle. Therefore frame
432 (p=1) equals frame 0 (p=0) by construction; the critic pass verifies it
by rendering p=1 and pixel-diffing against frame 0, and by reading the
last frames against the first.

## Colour law

Dark matte on #0b0e0d. Emerald/teal geometry, dimmed toward the background.
Gold #C9A227 only for live marks, and sparse: a band's ignition edge and the
chip's receipt flash. No red anywhere. No text, so no dashes of any kind.
