# iter-01-estate-field · ESTATE FIELD · builder notes

File: iterations/iter-01-estate-field.html
Exact byte count: 19167 bytes (wc -c, and printed in the page footer; limit 36,566)
Screenshot: shots/iter-01.png (1280 x 900)

## Build notes

- One stack per census family, families and member lists exactly as census.md (SOM-DOC-10959) section (b) prints them: 12 families, 54 public projects.
- Engine inlined as a subset of engine.js: splitmix64 Rng, seedFrom, Volume, sliceVolume, makeStack with 5 degree quantized angle cache and the single outline pass on the finished stack. Derivation semantics and RNG call order unchanged. Crate profile tables used for Tower, Slab, Dome, Crane, PlaneMarker; Page and HexCrystal use the engine's own local tables, as in engine.js.
- Stacks rest at 45 degrees. A hovered stack turns slowly in 5 degree steps; prefers-reduced-motion disables the turning and holds the static 45 degree frame.
- Gold #C9A227 appears in the interface only on the selected stack: its ground ring and its panel heading. (Engine-generated forms keep the palette's own gold voxels, as the crate specifies.)
- Estate status line and honest zeros are printed verbatim from the census tasking: 63 projects in the census (54 public itemized + 9 private counts-only), 280 delivery records, 108 goal workstreams; 0 production mints, 0 outside adopters, 0 revenue. Every registry UUID shown is labelled PROVISIONAL.
- No em dashes or en dashes in copy. Background #0b0e0d.

## Archetype and anchor per family

| Family | Archetype | Why | Anchor |
|---|---|---|---|
| Substrate | HexCrystal | The protocol itself: identity as crystal is the brand form | form anchored on UMBIT · 550efe69-3899-8000-8200-002bf26ac048 · PROVISIONAL |
| Imbue | Tower | The flagship stands tallest: a desktop you can hold | form anchored on Imbue · 550efe3c-69e8-8000-8200-00bc4dee02cd · PROVISIONAL |
| Proof Engines | Crane | Construction machinery: ITPM, rederive, verification lifts | form anchored on Spoken ITPM (rustgis-itpm) · 550efe2b-0a08-8000-8200-000813d26d1b · PROVISIONAL |
| Desks | Slab | A working desk is a broad flat surface over records | form anchored on SCPM · 550efeff-f04d-8000-8200-00d381034c22 · PROVISIONAL |
| Says & Vox | Dome | A city under one addressing dome; the voxel twin | form anchored on Says Network (all cities) · 550efede-ad33-8000-8200-02ea002b74e4 · PROVISIONAL |
| Hex Stratum | Tower | GeoHex site records map to Tower in the engine's type mapping; a standing marker on the grid | form anchored on GeoHex · 550efee9-6ad4-8000-8200-01233ebe1345 · PROVISIONAL |
| Instruments & Panels | Page | Panels and briefs: layered sheets of documented work | form anchored on Games (SPLAT, GEOHEX TD, Kestrel) · 550efee0-1dac-8000-8200-01a1142d7fbb · PROVISIONAL |
| Coordination Spine | Slab | A platform slab the agents stand on: hub, board, ledger | form anchored on Muse identity repo + Witness · 550efe85-4a1b-8000-8200-021a8c00810a · PROVISIONAL |
| Decision & Payments | PlaneMarker | A ground marker: the addressed point where a decision or payment lands | form anchored on UUID Payments · 550efe95-ec70-8000-8200-03814a0bb8db · PROVISIONAL |
| Harvest Program | Dome | A canopy under which outside work is exercised before absorption | form seeded from the family name · no registry address on record |
| Brand Factories | Page | Factories that output pages, dossiers and documents | form anchored on Cayman · 550efe5e-a99d-8000-8200-0024b0a35394 · PROVISIONAL |
| Omarchy Live | Slab | A desktop layer: a flat stratum laid over someone else's OS | form seeded from the family name · no registry address on record |

Name-seeded families (Harvest Program, Omarchy Live): no member project of either family has a record in registry.json, so the form is seeded from the first 16 bytes of sha256("family:<name>"), computed in-page, and the panel says so.

## Screenshot verdict

Second shot (after fixing a clipped third row in the first): all 12 stacks render as distinct objects on the dark field in a 4 x 3 grid, each with its family name, project count and archetype legible underneath, none clipped or overlapping. The Substrate stack is selected on load: gold ground ring, gold panel heading, gloss first, then count, the anchor line with the full UMBIT UUID and PROVISIONAL label, and the five member names, all legible in the side panel. The Crane (Proof Engines) is the darkest form on the field, since the engine draws its frame in near-black palette index 6, but its gantry silhouette and gold beam row still read as an object against the ground disc. The page footer sits below the 900 px screenshot fold; it is in normal page flow, not clipped.

CANNOT DO: A field of forms cannot show what any project does or whether it works: every stack is a shape derived from an identity, so the field teaches the estate's shape and scale but nothing about the state, quality, or truth of the work inside any family.
