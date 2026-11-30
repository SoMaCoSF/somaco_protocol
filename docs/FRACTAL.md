<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: FRACTAL.md
description: ARM 3 — the fractal segment: surface-stable fractal dithering, diffusion, encoding into identifier and avatar carriers, the encryption posture (claimed vs proven), and the founder's lensing model. Every claim graded EXERCISED / READ-ONLY / DESIGN / UNVERIFIED with its source file.
project_id: SOMACO-PROTOCOL-REPO
category: protocol
tags: [fractal, dithering, diffusion, lensing, dithercrypt, carriers, sig16, geohex]
created: 2026-11-29
version: 0.1.0
-->

# FRACTAL — surface-stable dithering, diffusion, encoding, encryption, lensing

**What this file is.** The fractal segment of the somaco_protocol presentation: how a
SoMaCo UUID stops being only an address and becomes a *surface* — a pattern of dots,
a field of colour, a crystal of facets — that can be rendered, photographed, zoomed,
and read back. This is the layer the founder's graphics live in: the octo-hex avatars,
the fractal-UUID hero on build.somacosf.com, the dither-zoom map fabric, the crest.

**Grading legend (used on every claim).** EXERCISED — code ran or a measurement was
taken and the record is on disk. READ-ONLY — read from source or a design record on
disk this sweep; not re-run. DESIGN — specified on paper, not built. UNVERIFIED — a
claim whose evidence is not on this disk. Where the founder's own patent-draft
documents make claims, they are printed *as claims in a draft filing* and graded
DESIGN/UNVERIFIED, never as measured fact. Publication boundary: the DitherCrypt
documents below are founder-drafted provisional patent material (patent-PREP); this
repo is local, and pushing it is the founder's tap (START-LOG.md laws).

```mermaid
flowchart LR
  ID["IMBUUID<br/>128 bits: fractal 12 (depth/domain/generation)<br/>signal 16 · derived tail 42"]
  ID --> ENC["Encoder is identity<br/>tail → xmur3 stream → Bayer point order"]
  ENC --> SURF["Surface<br/>dither field · LENS colour · crystal facets"]
  SURF --> CH["Channel<br/>render · zoom · JPEG/H.264 · screenshot"]
  CH --> LENS["Lens<br/>keyed read-back: pattern → identity"]
  LENS --> SCORE["Descend signal<br/>match quality per candidate → where to look next"]
  ID -.-> CARRIER["Avatar carriers<br/>octo-hex set, bit-exact, encoding is future intent"]
  ID -.-> DC["DitherCrypt layer<br/>payload diffused across carriers — DRAFT claims"]
```

---

## 1. Surface-stable: what the words mean here, and what is actually supported

"Surface-stable" is the estate's name for a pattern with three properties. Each is
graded separately, because they do not stand at the same height.

**(a) The pattern is a pure function of the identity — EXERCISED.**
In the working prototype (`~/workspace/ssfde-osm/`), a cell's dither pattern is
derived from its cell UUID and nothing else: same cell → same UUID → same pattern,
every session, no storage, no registry lookup. The derivation is specified in
`~/workspace/ssfde-osm/SSFDE-OSM.md` and implemented in `site/vendor/`
(`uuidv8.mjs`, `pattern.mjs`, `bayer.mjs`, `zoommap.mjs`); a verifier ships beside
it (`~/workspace/ssfde-osm/verify.mjs`). Stability here means: the surface is
*recomputable*, so it cannot drift from the identity it renders.

**(b) Zoom adds, never removes — EXERCISED, per-cell.**
The nested-set contract `set(k+1) ⊃ set(k)` holds per cell within a level: as zoom
deepens inside a level, visible dots grow monotonically (16 → 64) and no dot already
shown is withdrawn (`SSFDE-OSM.md`, "Zoom ↔ level ↔ dots"; the prototype's HUD
live-checks the invariant and would print VIOLATION). The same law ships in the
product: Imbue's MAP dither-zoom is "add-only (zoom descends into child hexes;
nothing disappears)" (`~/workspace/imbue/docs/CHANGELOG.md`, v0.34.10 tranche), and
the add-only ladder is drawn in `~/workspace/geohex-spec/geohex-fig3-ditherzoom.svg`.
**Boundary honesty, from the prototype's own note:** crossing a level boundary swaps
the tiling (9× more cells) and per-cell counts reset to 16 — the *fabric* refines
rather than the *set* growing. The proven contract is per-cell add-only, and this
segment claims exactly that, no more.

**(c) The encoded channel survives lossy re-encode — MEASURED for the colour
channel, READ-ONLY.**
The estate's read-back record reports the LENS colour channel (identity encoded as
colour, §4) surviving compression at measured bit-error rates: **BER 3×10⁻⁵ at JPEG
q75, 1.6×10⁻³ under H.264** (`~/workspace/imbue/docs/uuid-vision-READ-BACK.md` §2.6,
citing the LENS channel measurements; repeated in
`~/workspace/imbue/docs/sfde-vision-ZEV-LENS-NOTE.md`, SOM-DOC-10017). That is the
strongest surface-stability evidence on disk: identity read back after the surface
passed through the two codecs that destroy most embedded data.

**What is NOT established.** That a payload encoded into the octo-hex avatar images
survives a screenshot or a platform re-encode. No payload has been encoded into them
yet (§4b), so there is nothing to have measured. Any sentence claiming avatar
payload survival today is UNVERIFIED, and this segment does not make it.

---

## 2. The dithering model: the encoder is identity

The core mechanism, from the prototype sources (all READ-ONLY this sweep; the
prototype itself is EXERCISED per its own docs and verifier):

1. **Identity first.** For cell `(q, r, level)`, `hexCellUUID(q, r, level)` mints the
   cell's UUIDv8 deterministically (seed `hexcell:q:r`); `uuidToHexCell` recovers
   q/r/level from the value alone (`ssfde-osm/site/vendor/uuidv8.mjs`, byte-identical
   copy of the vendored gyst-hex encoder, md5-verified at copy time per
   `SSFDE-OSM.md`).
2. **The tail is the ink supply.** The pattern derives from the UUID's 42-bit
   content tail: `xmur3(tail)` seeds a deterministic stream
   (`site/vendor/pattern.mjs:30-57`, as mapped in the ZEV lens note).
3. **A fixed point order.** Points are taken in the recursive Bayer threshold order —
   64 points in strict rank order (`site/vendor/bayer.mjs:21-47`), reimplemented
   generatively from dither3d's `Dither3DTextureMaker.cs:44-58` (upstream
   `SoMaCoSF/dither3d`, MPL-2.0; algorithm only, no copied files — `SSFDE-OSM.md`).
   Because the order is fixed and the prefix property holds, showing the first *k*
   points is always a coarser reading of the same cell, never a different picture.
4. **Per-cell variation that cannot break the set.** A spatial-only transform
   (rotation, toroidal offset, bounded jitter ≤ 0.35 × finest grid pitch) varies the
   rendering per cell but *never reorders points* (`pattern.mjs:13-15`), so the
   nested-set invariant survives per-cell variation.
5. **Zoom maps to prefix depth.** Within a level, visible dots =
   `round(16 + t·48)` where *t* is the fractional position in the level's zoom range —
   dither3d's 25%→100% sub-layer law (`zoommap.mjs:37-45`; `SSFDE-OSM.md` table:
   L0 1200 m, L1 400 m, L2 133.3 m, L3 44.4 m cells).

**The same dither, shipped as a statistic.** Imbue's MAP "Programmable Fog Density"
layer renders records-per-tile as dithered ink marks inside each hex tile, √-scaled
to the fullest tile in view; a record carrying a registry UUID carries its chromatic
signature with it, "seeding the dither phase and the render swatch — a deterministic
rendering of the address, not a decoding of it (the D7 codetable is not claimed)"
(`~/workspace/imbue/docs/CHANGELOG.md`, fog-density tranche). Two disciplines from
that record bind this whole segment: marks are ink, never fog or transparency — the
layer renders a statistic and says so on the glass; and a deterministic *rendering*
of an address is not a *decoding* of it. Rendering is free; decoding is the lens (§6).

**Density is the founder's standing visual law** (estate record): density display =
statistic, captioned; point cloud / dither / lens / fog are math and information,
never physical substances. The graphics in this repo follow that law.

---

## 3. The diffusion model: one payload, many surfaces

"Diffusion" names two distinct things in the sources. They are kept separate here.

**(a) Diffusion across carriers — the DitherCrypt fractal-torrent design (DESIGN).**
The founder's patent drafts describe splitting a payload into UUID-tracked chunks
and diffusing the chunks across many carrier media files with *adaptive redundancy*
(redundancy 1×–6× assigned by chunk importance: critical / high / medium / low), so
the payload is reconstructed torrent-like from any subset of carriers above a
threshold, tolerating 20–60% carrier loss, with streaming reconstruction before
100% arrival (`~/workspace/user/files/DitherCrypt-Patent-v2.md`, claims 21–46;
fuller text in `~/workspace/user/files/dithercrypt_patent_v2.md`, §§FIG. 2–7).
Chunk metadata per claim 44: UUID identification, dependency mapping, redundancy
tracking, hash verification, temporal information. Grade: **DESIGN** — these are
claims in draft filings dated 2025; this sweep found no implementation of the
fractal-torrent layer on disk, and no measurement of it. The bandwidth figures in
those drafts (100–5000×) are the drafts' own claims and are graded UNVERIFIED in §5.

**(b) Diffusion across a field — shipped (EXERCISED as product behaviour).**
The MAP density layer (§2) diffuses *counts* across a tile field as ink: the signal
is spread over the surface at √-scaled density rather than concentrated in a number.
This is diffusion in the rendering sense — information distributed over an area so
the eye reads magnitude spatially — and it is the only diffusion on disk that runs.

**Not in the sources:** classical error-diffusion dithering (Floyd–Steinberg and
kin) appears nowhere in the estate material this sweep read. The estate's dither is
ordered (Bayer) and identity-derived. This segment does not retrofit the term.

---

## 4. Encoding into carriers

### 4a. The LENS colour channel — identity as colour (MEASURED, READ-ONLY)

Identity fields map onto colour channels exactly: **fractal12 = RGB444** (the
12-bit fractal field — depth 4 + domain 4 + generation 4 — is one 4-bit channel
each), and **signal16 = RGBA4444** (the 16-bit signal as four 4-bit channels)
(`~/workspace/imbue/docs/uuid-vision-READ-BACK.md` §2.6). The foundations facts file
carries the lens arithmetic: `rgb_lens = {bits: 12, sectors: 4096, nu_equiv: 20,
cells_at_nu_equiv: 4002}` (`~/workspace/gyst-foundations/facts.json`). Read-back
survival through JPEG/H.264 is measured (§1c). A colour is therefore a *readable
address fragment*: hold the right channel split and the surface gives back the
fractal placement and the signal of the thing it depicts.

### 4b. The avatar carriers — the octo-hex set (preservation EXERCISED; encoding DESIGN)

The founder's ruling (2026-10-30) stands at the head of the set's own record:
"Dont ever lose the Octo hex profile pics. they are sacred for more reasons.. we
will encode data into them." (`~/workspace/style-book/octo-hex-sacred/README.md`).
The record states the functional reason plainly: the originals are **future data
carriers** (UUID / fractal-dither lineage), and bit-exact preservation is
*functional, not sentimental* — a re-encode would destroy payload capacity.
Integrity is by `MANIFEST.sha256`, verified before any use; backup in the private
identity repo.

The set on disk (`~/workspace/avatars/`, 23 files, READ-ONLY this sweep — nothing
modified): the canonical set `avatar-1791900781755490835-0-*` in call-light and
darkmode variants and five state variants (idle, waking, working, making_something,
milestone_level_up) as WebP stills and MP4 motions, plus the four-file option set
`avatar-options-1791900685149585931-0-{1..4}.webp`. The grid geometry is in the
filenames and the pixels agree: the call-light master is a **714 × 1224 PNG named
7x12** — a 7-column × 12-row grid of 102 px cells, 84 cells — the surface a future
fractal-dither payload is shaped to occupy. **Grade of the encoding itself: DESIGN.**
The intent, the carrier, and the preservation discipline are on record; the encode
has not been performed, and no decode of an avatar exists to cite.

### 4c. The fractal-UUID hero — the identifier drawn as a crystal (READ-ONLY; deployed)

The build.somacosf.com hero asset (`~/workspace/build-dash/fractal-uuid.html`,
title "IMBUUID — the fractal UUID (UMBIT)"; motion set in
`~/workspace/fractal-campaign/motion/`) draws one UUID as **a hexagonal crystal of
37 cells in four bands** — type, depth, ceiling, provenance — with bands lighting by
depth (`data-depth` 0–3 gating inner/micro detail in the SVG source). It is the
page-scale version of the same claim the dither makes at cell scale: the identifier
has *interior structure at every zoom*, and the structure is the fields.

### 4d. The crest — fractal bands as law (EXERCISED as construction)

The family crest is built, not drawn: "UUID-128 rendered as a crystal with fractal
depth (depth bands 3/6/9/12); a flat symbol is wrong" (founder ruling 2026-10-30,
`~/workspace/style-book/STYLE-BOOK.md` §8 supersession; the octopus — intelligence +
reach — wears the crystal geodesic mantle inside the hex frame). The generator
computes the bands exactly: **facet rings of 6 / 12 / 18 / 24 = 2 × depth**, crown
to base, deeper band = finer facets — "counts are computed, not drawn"
(`~/workspace/style-book/crest-v1/gen_crest.py:189`,
`~/workspace/style-book/crest-v1/NOTES.md:41`). The bands 3/6/9/12 are the public,
visible form of the frame's fractal field: depth made legible at arm's length.

---

## 5. Encryption posture: claimed vs proven, at the same size

This segment separates the two columns the drafts themselves blur.

| Claim | Source | Grade |
|---|---|---|
| Payload chunks UUID-tracked, diffused across carriers, adaptive redundancy, reconstruction from partial sets (20–60% loss tolerated) | `DitherCrypt-Patent-v2.md` claims 21–46 | DESIGN — draft filing, no implementation found on disk |
| Bandwidth multiplication 100–5000× over the physical channel | same, claims 25/37 | UNVERIFIED — the draft's arithmetic, never measured here |
| Protein-fold compression at Fibonacci ratios F(n):1 up to 1597:1; IcoSphere point-cloud lensing; "Quibiitable" single-qubit encoding | `~/workspace/user/files/ditherCrypt_patent_main.md` §§1–6 | DESIGN / UNVERIFIED — provisional draft (2025-05-24); its performance table is stated, not measured; no code on disk |
| "Wrong lens yields meaningless data"; Fibonacci primes as key indices; 2^89 / 2^233 search spaces; "quantum-resistant" | `ditherCrypt_patent_main.md` §4, §6.3 | UNVERIFIED — asserted in the draft; no cryptanalysis, no implementation, no third-party review on disk |
| A keyed lens decodes; the wrong lens fails the decode | ZEV lens note citing the Rust route `harvest/ditherpath-src/src/lidar.rs:106-118, 134-140` | READ-ONLY — harvest code read by the note's author; keyed *decoding* of an occupancy field, which is access-by-key in the small, not the drafts' encryption claims |
| The address is not a credential: knowing an IMBUUID gives no power over the thing it names | `~/workspace/estate-presentation/protocol-core.md` §2 | Stated protocol property — the substrate's security posture is *separation* (identity ≠ capability), with ceilings committed to identity and enforcement at gates (protocol-core §3) |

**The posture in one paragraph.** What the estate can say today: identity is
legible by design (K0 decode is free and public), capability is committed and
attenuates monotonically, and a keyed lens is the specified mechanism by which a
surface withholds its reading from a holder without the key. What it cannot say:
that DitherCrypt encryption, folding compression, or steganographic diffusion has
been built or measured — those live in draft filings as claims awaiting
implementation and proof. This segment prints both halves at the same size, which
is the estate's credibility rule, and notes that the draft material is patent-PREP:
its mechanism detail is not a public claim until the founder rules otherwise.

---

## 6. Lensing: how a surface is read

The lens is the read side of the fractal. Four lens forms exist in the sources,
at four grades.

**(a) The perception lens — pattern → identity (prototype EXERCISED; scoring DESIGN).**
The lens is handed dots — rendered dots, compressed dots (BER per §1c) — and must
answer per cell and over the field: what is this, whose child is it, how sure am I,
and where do I look next (ZEV lens note §1, SOM-DOC-10017). Because the encoder is a
pure function of identity, reading is *re-derivation and matching*: regenerate the
candidate's pattern, compare against the observed dot set. The add-only prefix is a
ready-made confidence ladder — match quality at prefix depth *k* is a direct
posterior component. The note maps a ZEV-shaped scorer over this (scores `z_k`, one
distribution `p_k` over the field = the **descend signal** for dither-zoom), under
strict discipline: candidates are scored blind, no field-wide normalisation until
every `z_k` exists. The scorer is a design note ("we design the interface and the
pattern, never the network"); ZEV's own axioms are flagged UNVERIFIED in the note
itself, as properties of a third party's build known only from shared render boards.

**(b) The continuous lens — dither3d's Jacobian form (READ-ONLY, upstream).**
Upstream dither3d reads depth continuously: screen-space derivatives → SVD singular
values → spacing `s ≈ σ_max` → level `L = ⌊log₂ s⌋`, UV rescaled by 2^L
(`harvest/dither3d-src/Assets/Dither3D/Dither3DInclude.cginc:60-86, 130-139`, via
the ZEV note). The zoom-snap profile the estate builds on quantises away the
fractional part *f* at level boundaries; whether a scorer can consume *f* as a
continuous depth feature is flagged in the note as open design space, not claimed.

**(c) Focal depth — the fractal bands as focal planes (construction EXERCISED; reading DESIGN).**
The crest's bands (§4d) and the frame's 4-bit depth field make *depth a readable
coordinate*: band 3 is the focal plane you read at arm's length, band 12 the plane
you read under magnification, each ring's facet count exactly 2 × depth. Lensing,
in the founder's model, is choosing the focal plane: the same crystal, read at
band 3, gives the mantle's coarse facets (the summary); descended to band 12, it
gives the fine facets (the detail) — and because the pattern at every depth derives
from the one identifier, the planes cannot disagree. This is dither-zoom restated
as optics: **zoom is descent into the identifier, and the lens is whatever re-derives
the pattern at the chosen depth.** The GeoHex figures draw the same ladder
(`geohex-fig1-subdivision.svg`: icosphere L0→L3; cell counts follow C_n = 10·4ⁿ + 2
with exactly 12 pentagons at every level — topology, not taste,
`uuid-vision-READ-BACK.md` §2.6).

**(d) The GeoHex Lens — identity as a reading (DESIGN, paper only).**
`~/workspace/geohex-lens/SPEC.md` (SOM-DOC-10911) specifies a lens over a building
corpus that resolves each building at read time to two keys — a place key (the
GeoHex IMBUUID of the dirt cell) and a shape key (derived from the building's own
form) — plus the addressed column of layers above and below the dirt plane
(subterranean shells as negative layers). Its own header binds it: "Paper only:
nothing here is built… Identity here is a *reading*, not a *registration*." That
sentence is the lensing model in one line, and this segment adopts it as the
definition: **a lens computes identity from the surface at the moment of reading;
two parties running the same lens over the same surface derive the same keys.**

---

## 7. sig(16): quantization as diffusion-adjacent encoding

The frame's 16-bit signal field is where a continuous quantity is diffused into the
identifier. In the TurboQuant design the slot is taken at full strength: a 16-bit
Lloyd–Max quantised signature — 65,536 centroids — committed in the identifier, so
the identifier itself functions as the key-value address of the thing it names
(`~/workspace/estate-presentation/protocol-core.md` §7). The kinship with this
segment's subject is exact: quantisation is dithering's sibling operation — a
continuous value is not stored beside the record but *spread into a code* whose
reading is approximate-by-construction and exact-as-addressed. In colour, the same
16 bits are the RGBA4444 lens channel (§4a): the signal you can *see* on the
surface is the signal you can *decode* from the identifier.

Grade, per protocol-core §7: **spec and proof state.** The GYST spec (v2.1) is
complete, the codec byte-exact in two implementations, the surrounding claims graded
claim by claim in the estate's rigor pass — and zero production identities exist, so
sig(16) today is a measured design carried in every frame the estate mints, not a
running index. (The name TurboQuant stands past the current public-surface boundary;
protocol-core flags its publication as riding the founder's tap.)

---

## 8. The substrate the fractal stands on (measured)

- **T5, GEOHEX cells:** 201,152 mints · 0 collisions · 0 decode failures, cells
  injective and K0-decodable from the value alone — PROVEN
  (`~/workspace/estate-presentation/protocol-core.md` §5, corroborated by
  `~/workspace/gyst-foundations/facts.json`, SOM-DOC-10515).
- **T1, codec parity:** 1,200 / 1,200, Python ↔ JS, 0 mismatches — PROVEN (same
  sources).
- **GEOHEX pure-function property:** mint/decode with no network, no registry, no
  third party — PROVEN, 640 vector cases run inside a network-less sandbox
  (`uuid-vision-READ-BACK.md` §2.6 on `GEOHEX-SPEC.md`).
- **Frame:** fractal field 12 bits = depth 4 + domain 4 + generation 4; signal 16;
  derived tail 42; address space 2^116 across 2^24 classes; every identifier
  CONST + RAND (protocol-core §1; `facts.json` frame block).
- **Open, printed at full size:** the GeoHex geographic anchor is a candidate, not
  ratified; zero production cells minted; every estate identity is PROVISIONAL
  pending the founder's three mint rulings (protocol-core §§6, 8; START-LOG laws).

## Source map for this segment

- `~/workspace/ssfde-osm/SSFDE-OSM.md` + `site/vendor/{uuidv8,pattern,bayer,zoommap,hexmath}.mjs` + `verify.mjs` — the dither prototype: derivation, zoom law, boundary honesty.
- `~/workspace/imbue/docs/sfde-vision-ZEV-LENS-NOTE.md` (SOM-DOC-10017) — the perception lens, BER citations, Jacobian form, candidate discipline.
- `~/workspace/imbue/docs/uuid-vision-READ-BACK.md` §2.6 — LENS colour encoding (RGB444 / RGBA4444), measured BER, GEOHEX proof boundary.
- `~/workspace/imbue/docs/CHANGELOG.md` — shipped MAP dither-zoom (add-only) and Programmable Fog Density (dithered ink, chromatic signature seeds phase).
- `~/workspace/user/files/DitherCrypt-Patent-v2.md` (SOM-DOC-2507) + `dithercrypt_patent_v2.md` — fractal-torrent diffusion claims (draft filings).
- `~/workspace/user/files/ditherCrypt_patent_main.md` (SOM-DOC-5725) — IcoSphere lensing / protein-fold extension claims (provisional draft).
- `~/workspace/avatars/` (23 files, read-only) + `~/workspace/style-book/octo-hex-sacred/README.md` — the sacred carriers and the encoding intent.
- `~/workspace/style-book/STYLE-BOOK.md` §8 + `crest-v1/{gen_crest.py, NOTES.md}` — crest law, bands 3/6/9/12, facet rings 6/12/18/24 computed.
- `~/workspace/build-dash/fractal-uuid.html` + `~/workspace/fractal-campaign/motion/` — the 37-cell, four-band fractal-UUID hero.
- `~/workspace/geohex-spec/GEOHEX-SPEC.md` + figs 1–4; `~/workspace/geohex-lens/SPEC.md` (SOM-DOC-10911) — subdivision math, dither-zoom ladder, the dual-key lens design.
- `~/workspace/estate-presentation/protocol-core.md` §§1, 5–7 + `~/workspace/gyst-foundations/facts.json` — frame layout, T1/T5 grades, sig(16), rgb_lens figures.
