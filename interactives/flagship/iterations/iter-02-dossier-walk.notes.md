# iter-02-dossier-walk · notes

- Deliverable: `iterations/iter-02-dossier-walk.html`
- Byte count: 22790 bytes (wc -c, measured on the final file; the same number is printed in the page footer; limit was 36,566)
- Screenshot: `shots/iter-02.png` (1280 x 900)

## Verification

- Every UUID was checked against PAGE-UUID.md §2 and §5 and IDENTITY-AND-MAILBOXES.md §1 before printing. All 16 match the documents exactly. No discrepancy found between the task list and the docs.
- Engine subset check: the pure derivation code inlined in the page (palette, splitmix64 RNG, seedFrom, Volume, Tower / Page / HexCrystal generators, hires tables) was extracted and run in Node against the full verified engine.js for all 16 stops. Result: all 16 volumes cell-identical (dimensions and every cell) to `volumeFromIdentity(uuid, archetypeForType(typeOf(uuid)), "hires")`.
- Screenshot verdict: PASS. Stop 1 of 16 renders as one large banded Tower filling the stage, nothing clipped. The record card is legible, the full UUID is visible (wrapping to two lines), the position reads 1 / 16, the lineage strip shows root · site · page · sections 1·11 · kin with the current root tick in gold, and the footer byte count matches wc -c.
- Copy check: zero em or en dashes in the file (grep count 0). Gold #C9A227 appears in the interface only on the current lineage tick, the PROVISIONAL badge, and hover/focus states; the single gold voxel on the Tower roof is the engine's own antenna tip, part of the derived form, not interface decoration.
- Behaviour: prev/next buttons, left/right arrow keys, and clickable lineage ticks walk all 16 stops in registry order. Turntable rotates at about one turn per 63 seconds; prefers-reduced-motion holds a static 45 degree view. Display scale is 5 in makeStack, with CSS fitting the rendered canvas inside the stage.

## Record notes

- estate:somacosf and site:build.somacosf.com carry no PROVISIONAL badge in this page: the docs present them as pre-existing registry records (PAGE-UUID.md §2), while the page, its 11 sections, and both KIN records are labelled PROVISIONAL as their docs carry them.
- kin:muse-identity's parent is printed as the name site:hxphxh.somacosf.com only: IDENTITY-AND-MAILBOXES.md names the parent by site name and prints no parent UUID, so none is shown.
- Section cards print the sha256 prefix (first 12 hex chars) of the content hash from PAGE-UUID.md §5 and say so on the card.

CANNOT DO: The walk shows sixteen records one at a time, so the lineage it claims, parent committing to child by hash, is never visible as a structure: you see each node alone and must take the strip at the bottom on faith that the order is a tree.
