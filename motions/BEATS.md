<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: BEATS.md
description: Beat sheets for the three somaco_protocol explainers (the-flow, fractal-descent, decode), motion-studio discipline: deterministic PIL+ffmpeg, 1280x720, 12 fps, MP4 libx264 crf 20 yuv420p + GIF 640w palette pass. Plus the inventory of existing estate motions worth reusing.
project_id: SOMACO-PROTOCOL-REPO
category: motion
tags: [beats, motion, explainer, somaco-protocol]
created: 2026-11-29
version: 0.1.0
-->

# BEAT SHEETS — somaco_protocol motions

Discipline: `~/workspace/custom-skills/local-motion-studio/SKILL.md`. Motions are
programs, not generated videos: PIL frames, pure functions of progress `u`,
ffmpeg encode. Same spec, same frames, every time. Canvas 1280×720, 12 fps.
All beat text inside y∈[88,640]; chrome at the proven gyst-foundations
positions. Gold (#C9A227) marks live/active only. Emerald (#2E7D5F) is our
systems. No em or en dashes anywhere on card. Every figure on a card traces
to the facts source named in the sheet header; a card never upgrades a
candidate to a fact. Every minted identifier shown is PROVISIONAL and is
labeled so on card (founder minting law: production minting waits on the
three rulings).

Palette (estate dark matte, from build.somacosf.com):
PAPER (11,14,13) · PANEL (20,24,21) · INK (204,211,204) · MUTED (139,148,139) ·
FAINT (93,102,93) · RULE (35,42,36) · EMERALD (46,125,95) · GOLD (201,162,39).

```mermaid
flowchart LR
  B[Beat sheet] --> R[Render: PIL frames, pure f of u]
  R --> C[Critic pass: mid-frame per beat + end frame]
  C --> E[Encode: MP4 crf 20 + GIF 640w palette]
  E --> M[Measure: ffprobe duration, sizes, contrast]
```

---

## 1 · the-flow — BUILT (see the-flow/critic.md)

- **Subject:** the five stations every record in the estate travels:
  Record, Typed Identity, Gate, Witness, Surface.
- **Viewer:** a first-time reader of the protocol (human or agent) who has
  just landed on the presentation page.
- **End-state:** the viewer can state the flow in one line and knows the
  rule that closes it: nothing exits without a receipt.
- **Length:** 25.0 s · 300 frames · 5 beats × 60 frames.
- **Carrying beat:** beat 4, Witness. The receipt is the argument; the other
  beats earn it.
- **Facts source:** build.somacosf.com revamp copy (the five stations,
  verbatim station semantics); field layout from
  `~/workspace/estate-presentation/protocol-core.md` (substrate source);
  ledger figures from the delivery-ledger verification (280 records, chain
  PASS 1680/0, re-verified 2026-11-29); START-LOG.md laws.

| Beat | Claim (one per beat) | Visual | On-card text (complete) |
|---|---|---|---|
| 1 · RECORD | A thing enters as a record, nothing more | A record chip enters from the left and lands on station 1 of a five-station rail; example records type in beneath | "1 · RECORD" / "a thing enters as a record" / "an element in a model · a voxel over a vineyard" / "a panel on a desktop · a task claimed by an agent" / "it enters as a record, nothing more" |
| 2 · TYPED IDENTITY | The identifier carries type, domain and placement | The 128-bit field bar assembles segment by segment; the bit sum counts up to 128; the traveling chip receives the identity tag | "2 · TYPED IDENTITY" / "the record receives its IMBUUID" / field legend "type 12 · namespace 12 · ts/coords 24 · version 4 · fractal 12 · variant 2 · provenance 4 · sig 16 · tail 42" / running sum "= N BITS" / "the tail is DERIVED from the record, never random" / "PROVISIONAL" chip |
| 3 · GATE | Capability is checked against the ceiling the identity carries | A request bar rises past a ceiling line and is clamped back to it; three descending steps show parent to child attenuation | "3 · GATE" / "capability is checked against the ceiling" / "REQUEST" / "CEILING (carried by the identity)" / "what exceeds the ceiling does not proceed" / "a child holds at most what its parent holds" / "attenuation runs one way: down" |
| 4 · WITNESS (carrying) | The act is witnessed into an append-only, hash-linked ledger | Ledger blocks append left to right, each linked to the previous by a hash link; the traveling chip gains its receipt tag in gold | "4 · WITNESS" / "the act is witnessed, then written" / "append-only · each block points at the record before it" / "the estate ledger: 280 records · chain verified 1680 pass / 0 fail" / "+ RECEIPT" tag on the traveling chip |
| 5 · SURFACE | The thing appears where people work, receipt attached | The chip arrives at station 5; three surface chips (MAP, PANEL, PAGE) light; close lines land | "5 · SURFACE" / "the thing appears where people work" / "MAP" "PANEL" "PAGE" / "its receipt travels with it" / "NOTHING EXITS WITHOUT A RECEIPT." / "IDENTITY IS INFRASTRUCTURE" |

Rail: five station nodes span the frame for the whole film; the record chip
travels the rail continuously, one station per beat, so the flow is one
journey, not five slides. The active station wears gold; settled stations
wear emerald; unvisited stations stay RULE grey.

---

## 2 · fractal-descent — BUILT (see fractal-descent/critic.md)

- **Subject:** the fractal field of the identifier (12 bits: depth, domain,
  generation, 4+4+4) and the crest bands 3/6/9/12, shown as a descent that
  resolves at every scale.
- **Viewer:** a reader who has seen the-flow and asks what "fractal" means
  here, concretely.
- **End-state:** the viewer can say why the same surface reads correctly at
  every zoom: subdivision is add-only, parents remain as frames, and the
  dither is a statistic of the field, not a picture of a place.
- **Length:** 30.0 s · 360 frames · 5 beats × 72 frames.
- **Carrying beat:** beat 3, the second descent: the moment the viewer sees
  the child field carry the same structure as the parent.
- **Facts source:** protocol-core.md (fractal 12 = depth/domain/generation
  4+4+4); crest law (bands 3/6/9/12, MEMORY.md); GeoHex dither-zoom
  precedent (1 hex to 7, add-only, parents remain frames, SOM-DOC-10410);
  gyst-foundations facts.json (cells at nu: 10nu²+2, exactly 12 pentagons).
  Dither/diffusion treatment per Arm 3 (docs/FRACTAL.md) when it lands; this
  sheet does not pre-claim its results.

| Beat | Claim | Visual | On-card text (complete) |
|---|---|---|---|
| 1 · THE FIELD | The identifier carries a fractal field: depth, domain, generation | The 128-bit bar returns; the 12-bit fractal segment isolates and expands into its three sub-fields | "1 · THE FRACTAL FIELD" / "12 bits: depth 4 · domain 4 · generation 4" / "every identity knows where it sits in the descent" |
| 2 · FIRST DESCENT | Subdivision is add-only; the parent remains as the frame | One hex cell subdivides into 7; the parent outline stays drawn around the children; a dither field inside each child resolves from noise to order | "2 · DESCENT" / "one cell becomes seven; the parent remains the frame" / "nothing is replaced; detail is added" |
| 3 · SECOND DESCENT (carrying) | The same structure repeats at the child scale | The descent repeats into one child cell; its dither resolves identically; bands 3/6/9/12 ring the field and name themselves | "3 · THE SAME, SMALLER" / "bands 3 · 6 · 9 · 12" / "the child field carries the parent's structure" / "surface-stable: the read is the same at every scale" |
| 4 · DITHER IS A STATISTIC | Density on screen is a computed statistic of the field, never a photograph of space | The dither field is re-drawn as a counted grid; a counter tallies resolved cells; caption carries the visual-precision law | "4 · DITHER" / "density displayed is a statistic, captioned as such" / "point fields are math, not physical space" / counter "cells resolved: N (computed per frame)" |
| 5 · RETURN | Zoom back out: every level is still there | The camera returns through both descents; all three scales sit nested, each legible | "5 · EVERY LEVEL HOLDS" / "descend as far as the record goes" / "the identity does not change on the way down" / "IDENTITY IS INFRASTRUCTURE" |

Render notes: dither must be a deterministic function of (cell, frame) with
a fixed seed (determinism law, SOM-DOC-10218); no random module calls at
render time. GIF will carry an always-moving element; expect the deploy GIF
to drop a width class if palette size balloons (geohex-normal-ray-shells
lesson) and disclose the size either way.

---

## 3 · decode — BUILT (see decode/critic.md)

- **Subject:** an agent receives the presentation page's own UUID and
  unfolds it into the section registry the page was built from.
- **Viewer:** an agent operator (or an agent) holding the GIVE THIS PROMPT
  TO YOUR AGENT text from docs/PAGE-UUID.md.
- **End-state:** the viewer can perform the decode: take the page title
  UUID, K0-decode it, walk its child section UUIDs, and land on registry
  rows, knowing the registry issues identities and never resolves them away.
- **Length:** 25.0 s · 300 frames · 5 beats × 60 frames.
- **Carrying beat:** beat 3, the unfold: one identifier becoming a registry.
- **Facts source:** docs/PAGE-UUID.md (Arm 4: page title UUID + section
  child UUIDs + the decode prompt, all PROVISIONAL); protocol-core.md (K0
  decode; decode is not resolution; the registry issues, never resolves);
  proofs CONFIRMED T1 1,200/1,200 parity and T5 201,152 mints, 0 collisions,
  0 decode failures. The literal page/section UUIDs are drawn from
  PAGE-UUID.md at render time; this sheet invents none.

| Beat | Claim | Visual | On-card text (complete) |
|---|---|---|---|
| 1 · THE HAND-OFF | The page carries its own identifier | The page title block appears with its title UUID beneath it, labeled PROVISIONAL; the prompt card slides in beside it | "1 · THE PAGE NAMES ITSELF" / "this page carries a title UUID" / "PROVISIONAL" / "GIVE THIS PROMPT TO YOUR AGENT" |
| 2 · K0 DECODE | The identifier decodes where it stands, no registry lookup | The UUID expands into the field bar; fields name themselves as the decode reads left to right | "2 · DECODE IS LOCAL" / "type · namespace · placement · fractal · sig" / "decode is knowing; it is not resolution" / "the registry issues, never resolves" |
| 3 · THE UNFOLD (carrying) | The title's children are the page's sections | Child UUID chips bud from the title UUID, one per section, each landing on its registry row | "3 · ONE IDENTIFIER, A REGISTRY INSIDE" / "each section carries a child UUID" / "child of the title, capped by the title" / section names as they land (from PAGE-UUID.md) |
| 4 · THE WALK | An agent can traverse the whole page from the one identifier | A cursor walks title to section to registry row; each landing shows the row's gloss first, receipt second | "4 · GLOSS FIRST, RECEIPT SECOND" / "what the thing means, then how it is proven" / "T1 parity 1,200 / 1,200 · T5 201,152 mints, 0 collisions" |
| 5 · THE RETURN | The decoded page is the page you are reading | The registry folds back into the page; the title UUID re-seats at the top; close | "5 · THE PAGE YOU ARE READING" / "hand any agent the prompt; it can rebuild this page's map" / "every identifier on this page is PROVISIONAL" / "IDENTITY IS INFRASTRUCTURE" |

Render note: this film renders only after Arm 4's PAGE-UUID.md lands, so the
UUIDs on card are the build's own, dereferenced from that file in the same
act they are drawn (no-lies law).

---

## Inventory — existing estate motions worth reusing

All PIL+ffmpeg program motions, deterministic, already shipped and
critic-passed. Durations from the motion-studio Registry; sizes measured on
disk 2026-11-29 where a path is given. Reuse means embedding or linking the
existing file; none of these need re-rendering for this repo.

| Motion | s | On disk (size) | Why it belongs here |
|---|---|---|---|
| gyst-foundations | 25.0 | `~/workspace/gyst-foundations/gyst-foundations.mp4` (744,042 B) + `.gif` (1,797,066 B) | The maths film: frame assembles to 128, bijection mint/decode, fractal shelling. The decode and maths sections' primary motion. |
| proofs-pass | 30.0 | `~/workspace/rigor/proofs-2026-10-31/motion/proofs-pass.mp4` (271,113 B) | The claims proved or not, with the estate's own corrections carried on card. The honesty motion. |
| fractal-uuid | 18.0 | `~/workspace/fractal-campaign/motion/fractal-uuid.mp4` (714,120 B) | Bands 3/6/9/12 ignite ring by ring; the direct sibling and style source for fractal-descent. |
| protocol-m1 (THE PROTOCOL) | 25.0 | `~/workspace/protocol-motions/m1-protocol.mp4` (244,935 B) | Mint, cell, floating card, flow + receipt, dither-zoom subdivision. Closest existing cut of the-flow's argument. |
| protocol-m2 (THE SNAKE) | 25.0 | `~/workspace/protocol-motions/m2-snake.mp4` | One session UUID across three boards; chain head close. Lineage in motion. |
| flow-figure | 25.0 | Registry: `~/workspace/imbue-motion/flow-figure/` | One traced packet through five beats with a conservation bar. The direct ancestor of the-flow's rail. |
| geohex-dither-zoom | 30.0 | `~/workspace/imbue-motion/geohex-dither-zoom/geohex-dither-zoom.mp4` (234,358 B) | 1 hex to 7, add-only, parents remain frames. fractal-descent beats 2 and 3 rest on its precedent. |
| geohex-uuid-decode | 36.0 | Registry: `~/workspace/imbue-motion/geohex-uuid-decode/` | Decode explainer: placement from the ID, anchor outside. Companion to the decode film. |
| volumetric-uuid | 24.0 | `~/workspace/imbue-motion/volumetric-uuid/volumetric-uuid.mp4` (367,673 B) | Address is not payload; 65,536 addresses, 128 bits each. Schema depth. |
| prism-normals | 36.0 | `~/workspace/imbue-motion/prism-normals/prism-normals.mp4` (388,670 B) | The 12-bit fractal field drawn as colour over the 128-bit layout bar. fractal-descent beat 1's visual source. |
| hexfont-somaco | 36.0 | Registry (GIF 1.54 MB) | Typing is minting; the K0 decode card in motion. |
| fractal campaign + campaign plates | 18.0 | `~/workspace/fractal-campaign/motion/` | Triple-ship siblings (SVG + interactive HTML) of fractal-uuid. |
| the-seam | 24.0 | `~/workspace/diagrams/the-seam/motion/the-seam.mp4` (243,370 B) + `.gif` (694,447 B) | Layers assemble, the seam draws last in gold. Proof-engine motion. |
| rederive-essence | 15.0 | `~/workspace/diagrams/rederive-essence/essence.mp4` (116,892 B) | Record crosses the seam, kernel re-derives, receipt stamps the volume equality. |
| residency-scale-ladder | 24.0 | `~/workspace/diagrams/residency-scale-ladder/residency-scale-ladder.mp4` (175,114 B) + `.gif` (206,240 B) | The gold protocol spine drawn continuously across scales. |
| tessera-bridge | 20.0 | Registry: `~/workspace/diagrams/tessera-bridge/` (GIF 0.57 MB) | The Omarchy bridge in five beats; tonight's build in motion. |
| city-assembles | 15.0 | `~/workspace/vox-motion/city-assembles.mp4` (635,714 B) | Voxel twin: identity-bearing elements rise dense, context stays quiet. LOD doctrine in motion. |
| atlas-architecture | 96.0 | Registry: `~/workspace/imbue-motion/atlas-architecture/` (GIF 2.50 MB) | The long cut: view = f(registry), the full Atlas argument. |

Not motions but motion-adjacent, for the page build: the build.somacosf.com
hero assets (hero.js, hero-data.bin, fractal-uuid.html/.svg) carried into
the revamp deployment byte-exact.
