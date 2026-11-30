<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: PLATES.md
description: Index of the SVG plates built by Arm 6 (infographics) for the somaco_protocol repo: what each plate draws, its dimensions, its gold focal, and its source of record.
project_id: SOMACO-PROTOCOL-REPO
category: graphics
tags: [svg, infographic, plates, index]
created: 2026-11-29
version: 0.1.0
-->

# PLATES — graphics/

Four self-contained SVG plates, hand-authored by `gen_plates.py` (computed
geometry, 4px grid, semantic-role palette, single-pass escaper). Estate
palette: bg `#0b0e0d`, slate text, emerald `#2e7d5f`, gold `#C9A227` on
exactly one focal element per plate. No em or en dashes in any plate text.
Every plate was XML-parse-checked (well-formed, viewBox set) and rendered
to PNG and read back before landing here.

```mermaid
flowchart LR
  A[uuid-anatomy.svg<br/>the 128-bit frame] --> F[the-flow.svg<br/>five stations, one chain]
  F --> B[fractal-bands.svg<br/>the crest, bands 3/6/9/12]
  B --> T[page-tree.svg<br/>the page, encoded]
```

| Plate | Size | Draws | Gold focal | Source of record |
|---|---|---|---|---|
| `uuid-anatomy.svg` | 1440 × 712 | The 128-bit field bar at 10 px per bit: TYPE 12, NAMESPACE 12, TS / COORDS 24, VERSION 4 (value 8), FRACTAL 12 with DEP 4 / DOM 4 / GEN 4 sub-split, VARIANT 2, PROVENANCE 4, SIG 16, TAIL 42; bit-offset axis 0 to 128; per-field gloss columns; CONST + RAND line; proof line (T1 1,200 / 1,200; T5 201,152 mints, 0 collisions, 0 decode failures) | The SIG segment: the signal field is the estate's signature | `~/workspace/estate-presentation/protocol-core.md` sections 1, 5, 7 (substrate source + GYST foundations facts) |
| `the-flow.svg` | 1440 × 736 | RECORD, TYPED IDENTITY, GATE, WITNESS, SURFACE as five stations; a dashed drop from each station to its receipt chip; the receipt chain R1 to R5 linked by prev = SHA-256 of the prior raw line; the measured ledger line (280 records, verifier PASS 1680 / FAIL 0) | The WITNESS station | build.somacosf.com section 02 + Arm 5 ledger verification, re-run 2026-11-29 |
| `fractal-bands.svg` | 1440 × 936 | The crest law drawn: UUID-128 as a crystal of concentric hex rings over a dither field seeded by the identity; the four band cards (BAND 3 TYPE, BAND 6 DEPTH, BAND 9 CEILING, BAND 12 PROVENANCE); a dither-zoom descent strip, DEPTH 0 to 1 to 2, a hex in every cell | The crystal core | Crest law (MEMORY: UUID-128 as crystal, fractal bands 3/6/9/12) + fractal-uuid plate registry entry (SOM-DOC-10815) for band names |
| `page-tree.svg` | 1440 × 896 | The recursive page encoding with the real minted values: the page node (build.somacosf.com, page UUID `551efea8-49e0-8200-8c00-0275da8b7094`, PROVISIONAL, content SHA256 prefix) over a spine to 11 section child nodes (01 PREMISE, 02 FLOW, 03 SCHEMA, 04 MATH, 05 OMARCHY, 06 EXECUTABLE, 07 ESTATE, 08 PROOF, 09 ROOM, 10 DNA, 11 DOOR), each card carrying its full child UUID split at the group boundary, its content SHA256 prefix, and GEN n · PROVISIONAL; record ticks beneath each; the registry band (87 records: SITE 46 at 0x550, LAYER 40 at 0x551, REGISTRY 1 at 0x558) | The page node: the page is live | `docs/PAGE-UUID.md` section 5 (the minted registry, verified in the mint run) + build.somacosf.com section list from `~/workspace/sites/build/index.html`. Redrawn 2026-11-29 after PAGE-UUID landed; the first draw was DRAFT with no values (see verification addendum) |

## Rebuild

`python3 gen_plates.py` regenerates all four plates in place. Fixes land in
the generator, never as hand edits to the SVGs, so the plates stay
re-derivable.

## Verification record (2026-11-29, Arm 6)

- XML parse: all four well-formed, viewBox set, no em/en dash characters.
- Render read-back (headless Chrome at native width): two defects found and
  fixed in the generator: the anatomy bar first drew segment widths in bits
  instead of pixels (10x too narrow), and the fractal ring labels ran under
  the band cards (shortened to ring names; the cards carry the glosses).
- Gold audit after fixes: anatomy 1 element (SIG segment), flow 1 element
  (WITNESS station, border + its own eyebrow), fractal 1 element (core),
  page-tree 1 element (page node + its own label; the DRAFT line is ink,
  not gold).

## Verification addendum (2026-11-29, page-tree redraw with minted values)

- `docs/PAGE-UUID.md` landed after the first draw (Arm 4: page + 11 section
  UUIDs MINTED-PROVISIONAL, stranger-verified in the mint run, 12 of 12
  tails recompute). `plate_tree()` in `gen_plates.py` now draws those
  values: the page node carries the full page UUID, its PROVISIONAL /
  type / depth / gen decode line, and its content SHA256 prefix; each
  child card carries its full child UUID (split at the group boundary),
  its content SHA256 prefix, and GEN n · PROVISIONAL. The DRAFT footer
  is gone; the footer now states the values' source and mint-run grade.
- Regeneration is deterministic (fractal dots seeded): the other three
  plates came out byte-identical (sha256 checked before and after).
- XML parse: page-tree.svg well-formed, viewBox `0 0 1440 896`, no em/en
  dash characters, no DRAFT text. Gold audit: exactly one focal element
  (the page node: border + its own eyebrow); all UUID and SHA text is ink
  or faint, never gold.
- Cross-check: every child UUID half and every SHA256 prefix in the SVG
  was matched programmatically against `docs/PAGE-UUID.md` section 5
  (11 of 11 OK). Render read-back at 1440 wide: values legible, cards
  contain their text, nothing overflows.
- Backups: `gen_plates.py.bk-20261129-pagetree`,
  `page-tree.svg.bk-20261129-draft` (the DRAFT draw, preserved).
