# FLAGSHIP — running notes

Coordinator log for the flagship iteration engine (founder directive 2026-11-29,
main chat): one self-contained HTML file, zero external assets, ≤ 36,566 bytes
(the exact size of kestrel45.html), walking the estate with IMBUUID throughout,
every addressed thing carrying a sprite-stack form derived from its own
identifier — at HIGH resolution (the founder's correction to the charm-scale
first try): voxel footprints 48–64 px, slice counts 64–96 where geometry
allows, display scale 4–6×.

## Grounding (2026-11-29, coordinator, before any build)

- `cargo test` in ~/workspace/rustgis-sprite-stacking: **PASS, 8/8**
  (carve round-trip, carve contradiction, every-archetype nonempty,
  identity varies, render nonempty/turns, silhouette width, determinism,
  slice geometry). Run with `~/.cargo/bin` on PATH (cargo is not on the
  default PATH on this VM).
- Crate semantics to port (from source, read 2026-11-29):
  - splitmix64 PRNG; seed = lo64(uuid bytes 0..8 LE) XOR rotl(hi64, 23)
    XOR (archetype discriminant << 56). Discriminants: Tower 0x11,
    Slab 0x22, Dome 0x33, Crane 0x44, PlaneMarker 0x55.
  - BODIES = [1, 2, 3, 8, 9]; palette indices per palette.rs (4 = gold
    #C9A227, live/selected only; 5 = pale glass; 6 = dark frame).
  - Render protocol: symmetric centre (w-1)/2, squash 0.75, spacing 1.0,
    lift round(z · spacing), nearest sampling, slices ascending (higher
    overwrites), outline the finished stack once, never per slice.
  - Type rule: the archetype is chosen by the record's TYPE; the identity
    seeds only variation inside the family. Same address = same object,
    byte-stable.
- Registry discipline (from docs/PAGE-UUID.md): type 0x551 LAYER under
  site:build.somacosf.com `550efe4c-3cb6-8000-8200-007f41bdf433`; ns 0xefe
  constant; tail = low42(sha256(canon(content))), content names the
  parent; ts = first 24 bits of sha256(canon(name)); prov 0x3 (CLAUDE);
  sig 0; ALL mints PROVISIONAL.
- Byte budget: 36,566 bytes per iteration file, measured, printed in the
  iteration footer and the gallery.
- Facts sources only: repo docs (MATHS.md, FRACTAL.md, PAGE-UUID.md) and
  ~/workspace/estate-presentation/{census.md, vercel-census.md}. Honest
  zeros (0 production mints / 0 adopters / 0 revenue) appear wherever an
  iteration states estate status.

## Phases

1. ENGINE — engine.js + engine-test.html + parity check vs the crate.
2. ITERATIONS 01–06 — first batch.
3. REGISTRY + GALLERY — flagship gallery record + per-iteration child
   mints (PROVISIONAL), REGISTRY.md, gallery.html.

(Phase entries appended below as they land.)

## Phase 1 — ENGINE (2026-11-29, engine builder)

- **Parity: 15/15 PASS.** `engine-parity.mjs` runs the crate example
  `crates/rustgis-sprite/examples/dump_volume.rs` (new file, augment only;
  no crate source modified) for the 3 test UUIDs x 5 crate archetypes and
  diffs w/d/h/filled_count/FNV-1a-64 over raw cell bytes against
  engine.js profile "crate": all 15 lines identical. The JS port uses
  BigInt splitmix64 with a 2^64-1 mask; RNG call order transcribed
  call-for-call from identity.rs.
- **Files:** engine.js 25,069 B (shared engine; the 36,566 B budget binds
  the iteration pages, which inline it); engine-test.html 28,016 B
  (self-contained, engine inlined, zero external assets);
  engine-parity.mjs 1,786 B; shots/engine-test.png (static 45 degrees)
  + shots/engine-test-angle2.png (mid-turn).
- **Hires parameter decisions** (full tables in engine.js header comments;
  same generator structures, scaled ranges): Tower footprint 48-58 x
  44-54, height 64-92, floor banding every 4th layer glass — the band
  pitch choice: hires height is native slice count, so a 4-layer pitch
  reads as one floor at a glance at scale 4-6x; taper over the top 4
  layers in steps of 2 (chance 60); antenna 2-6 with gold tip. Slab
  52-64 x 36-48, height 10-16 (+2 rooftop = 10-18 slices), two rooftop
  blocks (second at chance 40, glass). Dome radius 24-31 (footprint
  49-63), hemisphere kept, z subdivided x2 (slices ~2*radius). Crane
  52-60 x 36-44, height 48-70, 2x2 legs, braces at quarter + mid height,
  trolley drop 10-20. PlaneMarker fixed 52x60, flat (6 slices), fuselage
  3 wide, pad diamond radius 28.
- **New local archetypes** (discriminants local to this engine: Page
  0x66, HexCrystal 0x77): Page = 52x60 sheet-stack, 44-64 sheets, frame
  edge / light interior, chance 8 glass sheet, chance 12 body sheet,
  every 8th sheet a 2-thick frame edge, top sheet stepped in by 3 with
  ONE gold bookmark tab (3 cells, top-edge corner); no per-sheet
  rotation (slices stay axis-aligned). HexCrystal = hex mask 49-57
  wide, 64-96 slices, radius shrinking in steps (step length 6-10)
  spread proportionally over the full height, band rings at the
  3/6/9/12 proportions of height (glass perimeter on the band layer,
  frame perimeter on the layer above), gold only as the single apex
  voxel.
- **Type mapping:** archetypeForType: 0x551 -> Page, 0x559 ->
  HexCrystal, 0x550 -> Tower (site as a standing tower — a presentation
  choice), unknown -> Slab. The five crate archetypes stay directly
  callable by name.
- **Derivation fix (round 1 -> 2):** the first test shot showed
  kin:muse-identity's crystal collapsing into a 1-voxel needle for its
  top third — a linear step shrink (2-3 per step) exhausts the radius
  at ~60% of height. Fix: the step taper is spread proportionally over
  the full height so radius reaches ~1 only at the top. Round 1 also
  overflowed the 1280px viewport (crate caption clipped); cell widths
  narrowed. Parity re-verified 15/15 after the fix (crate generators
  untouched by it).
- **Legibility verdicts** (builder's own reading of
  shots/engine-test.png at 45 degrees, cross-checked at a second
  mid-turn angle in shots/engine-test-angle2.png):
  - Page (page:build/index, 52x60, 44 slices): PASS — reads at a glance
    as a stack of sheets: white top sheet, dark layered sides with
    visible sheet banding, gold bookmark tab at the top sheet's corner.
    At the near-axis angle the individual sheet lines are finely
    readable on the side face.
  - HexCrystal (kin:muse-identity, 51x51, 84 slices): PASS after the
    taper fix — slender stepped crystal, three glass/frame band rings
    readable, single gold apex voxel.
  - HexCrystal (kin:witness, 49x49, 75 slices): PASS — wider terraced
    crystal, band rings readable, gold apex; tellable from
    kin:muse-identity at a glance (colour, terrace width, proportions).
  - Crate Tower (kin:witness UUID, profile crate, 8x7, 22 slices,
    scale 6x): PASS — small banded tower with glass floor bands and a
    gold antenna tip; carries the parity story beside the hires forms.
- **Render protocol as implemented:** slices pre-rendered once to
  offscreen canvases; per quantized angle (5-degree steps, cached per
  stack) the finished stack is rendered once offscreen (translate to
  anchor, scale(1, 0.75) squash, rotate, drawImage nearest, lift
  -round(z * 1.0) * scale, ascending), then outlined ONCE by stamping
  its finished silhouette in frame colour at the 8 neighbouring
  offsets of one source pixel x scale behind the stack. Deterministic:
  same UUID -> same volume bytes, both profiles (verified in Node).
  prefers-reduced-motion and ?still=45 both render one static 45-degree
  frame.

## Amendment (Prime, 2026-11-29, founder direction via Prime)

- ITERATION 07 added: slug "the-descent" — Prime's own thesis, interactive.
  One identity (the page UUID 551efea8-49e0-8200-8c00-0275da8b7094) as a
  hi-res stack; the visitor descends: page → 11 section children as a
  stack of layers → one section de-slices into its field strata → the
  128-bit layout as the final floor; each layer's gloss and receipt
  appears as it lands. Claim: the protocol's depth is something you
  travel, not something you're told. Same constraints (≤ 36,566 B,
  single file, screenshot-verified, own provisional UUID).
- GALLERY HONESTY: every iteration's gallery entry carries a
  "CANNOT DO:" line written by its builder, naming what that expression
  fails to express (e.g. the field cannot teach decode; the turntable
  cannot show the chain). Kept if honest. The gallery is a workshop,
  not a trophy wall; the founder chooses the flagship with the
  cannot-do lines in view.
- Both requirements are baked into the Phase 2 dispatch briefs
  (iterations 01–07) and the Phase 3 gallery brief.

## Phase 2 · Iterations 01–07 (all landed, all screenshot-verified by their builders, byte counts spot-checked by the coordinator against wc -c: 7/7 exact)

| # | slug | bytes | verdict (builder's screenshot reading, condensed) |
|---|---|---|---|
| 01 | estate-field | 19,167 | 12 census-family stacks in a 4x3 field, all distinct objects; 10 families anchored on registry UUIDs, 2 (Harvest Program, Omarchy Live) name-seeded and labelled as such. One clip fix (third row) across two shots. |
| 02 | dossier-walk | 22,790 | 16-stop registry walk; inlined engine subset proven cell-identical to engine.js for all 16 stops under Node. Tower at stop 1 fills the stage, card legible, lineage strip with gold current tick. |
| 03 | de-slice | 15,236 | States A/B/C all shot and read: whole stack (one recentring fix), separated strata beside the 11 children, nine field bands at true proportional widths summing to 128. |
| 04 | flow-rail | 22,626 | Five distinct station forms; receipt chip is the real section-2 content-hash prefix e2250176. Honest seam recorded by the builder: the crate archetypes carry their own single gold accent voxels (antenna tip, hook, apex, bookmark); page-authored gold is only the chip and the arrived underline. |
| 05 | says-field | 11,340 | Census itemizes exactly 2 Says projects; the field holds 2 stacks and prints that count rather than padding. Both registry-addressed, 0 name-seeded. Gold caps are single voxels, zoom-crop confirmed. |
| 06 | the-chain | 15,367 | Builder counted 280 records in deliveries.jsonl (matches the census floor) and verified the chain at build time: 279/279 prev links recompute, 0 mismatches. 6 full blocks with real sha256 prefixes, 274 mini blocks, arithmetic printed on the page. |
| 07 | the-descent | 14,761 | Prime's thesis piece. Live in-page K0 decode of the section-3 child agrees with PAGE-UUID.md field for field (type 0x551, ns 0xefe, ts 0x271fdb, depth 3, gen 3, prov 0x3, sig 0, tail 0x2b0f06a45de). Floors 0 and 3 shot and read. |

CANNOT DO lines: one per iteration, builder-written, printed verbatim
in REGISTRY.md and gallery.html (coordinator diffed the gallery copy
against each notes.md: 7/7 identical).

## Phase 3 · Registry + gallery

- Mint: `flagship-mint.py` (coordinator-written, page-uuid-mint.py
  pattern). Gallery record page:build/flagship =
  551efe5a-2fec-8200-8c00-034904b8940f (depth 2, under site:build);
  children depth 3, generation = iteration number; every record's
  decode + tail asserted inside the run. Machine output:
  registry-data.json. The gallery commits to a manifest hash over the
  iteration files (a file cannot hash itself into its own mint);
  stated openly in REGISTRY.md and the script header.
- REGISTRY.md: gallery record, mint discipline, iteration table with
  diff lines, all seven CANNOT DO lines, reproduce command.
- gallery.html (12,940 B): header gloss, gallery ID block, seven cards
  (verified screenshot thumbnail, bytes, child UUID, diff line,
  CANNOT DO line, open link; second views for 03 and 07), engine
  footer. Verified by the coordinator: full-page screenshot read
  (shots/gallery.png: all seven thumbnails render real content, no
  broken images, no overlap), all link targets exist on disk, and a
  scripted cross-check confirmed every UUID and byte count printed in
  gallery.html and REGISTRY.md matches registry-data.json (25/25).
- Disclosure: the gallery was built by the COORDINATOR, not a child
  builder. The gallery-builder spawn was refused ("subagent bootstrap
  is no longer authorized") after eight children had run in this
  batch; rather than leave Phase 3 unbuilt, the coordinator executed
  it to the same brief and the same verification gates.
- Nothing deployed, nothing pushed. The batch is staged for Prime's
  integration pass and the founder's tap.
