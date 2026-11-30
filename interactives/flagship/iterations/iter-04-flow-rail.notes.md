# iter-04-flow-rail · notes

- File: iterations/iter-04-flow-rail.html
- Bytes: 22626 (wc -c, verified after final edit; the same count is printed in the page footer)
- Single self-contained HTML, zero external assets. Engine subset inlined verbatim in derivation semantics (splitmix64 RNG order untouched): Slab, HexCrystal, Crane, Tower, Page generators + hires tables + sliceVolume + makeStack.

## Station to archetype assignment

- RECORD → Slab (seeded from the page UUID)
- TYPED IDENTITY → HexCrystal (seeded from the page UUID)
- GATE → Crane (seeded from the page UUID)
- WITNESS → Tower (seeded from the page UUID)
- SURFACE → Page (seeded from the section 2 flow child UUID 551efec3-5fdd-8302-8c00-0219d39643d9)

Traveller: plain grey block at RECORD; at TYPED IDENTITY it swaps to its derived stack (page UUID 551efea8-49e0-8200-8c00-0275da8b7094, PROVISIONAL, type 0x551 to Page via the engine's own archetypeForType) and is labelled with the UUID. At GATE it pauses while a frame around the Crane station flashes frame greys; the caption reads "checked against its ceiling · the registry issues, never resolves" (ceiling from PRD section 05 table row 03; registry phrasing from PAGE-UUID section 6). At WITNESS a gold receipt chip lands: "RECEIPT · e2250176", labelled in the line under the rail as the sha256 prefix of the section 2 flow content hash, per PAGE-UUID section 5. At SURFACE it arrives with the chip kept and a gold underline. RUN plays the journey once in about 8 s; RESET returns it. prefers-reduced-motion renders five static frames in a row with the receipt on the last frames and disables the buttons. A ?still=1 mode renders the arrived state statically.

Under the rail, one line of protocol truth condensed faithfully from PAGE-UUID section 6: a record's identifier commits its class, its placement, and a hash of a content object that names its parent and hashes its content.

## Screenshot verdict

shots/iter-04.png (initial state) and shots/iter-04-still.png (arrived state), both read after capture. Five distinct station forms stand on the rail (Slab, HexCrystal cone, Crane frame, Tower, Page stack), the plain traveller block is visible on the Slab at RECORD, station and archetype labels are fully legible after a label-placement fix, and the still shot shows the traveller arrived at SURFACE with the gold receipt chip, gold underline, full UUID line, and SURFACE caption. Nothing is clipped inside the canvas; the page footer sits below the 900 px fold of the verification shot and is present in the file. Known seam, stated plainly: the engine's own archetypes carry single gold accent voxels by design (the Crane beam and hook, the HexCrystal apex, the Page bookmark tab, the Tower antenna tip) and derivation semantics were not altered to remove them; page-authored gold is only the receipt chip and the arrived underline.

CANNOT DO: The rail shows a record being checked, but it cannot show the check itself: the ceiling comparison and the registry's refusal to resolve happen offstage, so the gate is a pause and a flash standing in for a verification the page never performs.
