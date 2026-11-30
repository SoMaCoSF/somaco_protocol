# iter-07 · THE DESCENT · notes

- File: iter-07-the-descent.html
- Exact bytes: 14761 (limit 36,566; footer prints 14761, verified by wc -c after final edit)
- Single self-contained HTML, zero external assets. Engine subset inlined: Page generator, seed, splitmix64 RNG with call order untouched, slicing, draw time rotation renderer with variable spacing for the de-slice floor, plus a small live K0 field decoder written from the R1 SS0 layout.
- All registry data verified against PAGE-UUID.md §3 and §5 before printing: page UUID, parent site UUID, whole page sha256, all 11 section UUIDs, generations, and the §3 schema content sha256 prefix be5fa653.

## Screenshot verdicts

- shots/iter-07.png (Floor 0, 1280x900, read): PASS. The hires Page stack reads as a sheet stack object: a bright top sheet with frame edge and the gold bookmark tab at its corner, banded sheet edges stepping down the sides, gold floor marker on FLOOR 0 in the rail, gloss first, full receipt block legible below.
- shots/iter-07-bits.png (Floor 3 via ?floor=3, 1280x900, read): PASS. The nine band bar spans full width with widths proportional to 12/12/24/4/12/2/4/16/42; every band shows its width and the live decoded value, and the 2 bit variant band is genuinely sliver thin, which is the proportion telling the truth. The full live decode line below the bar states every field in text.

## Live decode check

PASS. The in page decoder extracts fields MSB first from the chosen section UUID bytes. For the default §3 schema (551efe27-1fdb-8303-8c00-02b0f06a45de) it prints type 0x551, ns 0xefe, ts 0x271fdb, ver 8, depth 3, domain 0, gen 3, variant 0b10, prov 0x3, sig 0, tail 0x2b0f06a45de. This agrees with PAGE-UUID.md §5's stated pattern for every child (type 0x551, ns 0xefe, version 8, variant 0b10, depth 3, generation = section number, prov 3, sig 0) and with the raw bytes of the UUID itself (ts bytes 27 1f db, fractal group 8303). No discrepancy found.

## CANNOT DO:

CANNOT DO: The Descent lets you travel the depth, but travel is not verification: the visitor descends through forms derived from the identifiers and never once recomputes a tail or a hash, so the one act that would make the commitment real, checking, is the one thing this piece only describes.
