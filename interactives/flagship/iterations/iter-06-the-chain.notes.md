# iter-06-the-chain · build notes

- Deliverable: iterations/iter-06-the-chain.html
- Byte count: 15367 bytes (wc -c; the same number is printed in the page footer, set self-consistently at build time). Budget was 36566 bytes; single self-contained file, zero external assets.
- Screenshot: shots/iter-06.png

## Counted records

- Counted by me at build time from ~/workspace/selfport/deliveries.jsonl: 280 records (python line count and JSON parse agree).
- Discrepancy: none. The count matches the census floor of 280 in the room-receipts brief exactly, so the page prints 280 and the verdict subline "count is a floor · backfill owed".
- Arithmetic on the page: 280 total · 6 drawn full (#001, #002, #003, #278, #279, #280) · 274 compressed (#004 to #277, drawn as exactly 274 mini blocks) · 280 minus 6 = 274.
- Verdict numbers: "chain PASS · 1680 checks · 0 failures" taken from the room-receipts brief (gen_selfport.py --verify, re-verified 2026-11-29; 1680 = 280 records x 6 checks). Not recomputed by the page; the button animates a sweep and lands the brief's verdict.

## Hash prefixes embedded, and how computed

Method: python3 + hashlib.sha256 over the RAW LINES of deliveries.jsonl (bytes as read, split by line). Each full block's identity bytes = the first 16 bytes of its own record's sha256 digest, fed to the inlined Slab generator (crate profile) from flagship engine.js; RNG order untouched, only the parts used were inlined.

Own sha256 prefixes (12 hex) embedded, one per full block:
- #001: 23abc829934b (prev: GENESIS, from the record itself)
- #002: 1c883afa245c (prev: 23abc829934b)
- #003: 40ea68a8bdf6 (prev: 1c883afa245c)
- #278: 4d153731e15e (prev: d90b74ee3751)
- #279: 679317e0a424 (prev: 4d153731e15e)
- #280: 5927ab07f232 (prev: 679317e0a424)

Build check: every record's prev field was compared against the sha256 of the previous raw line: 279 of 279 links matched, 0 mismatches. The d90b74ee3751 prefix for #278's prev is the sha256 of raw line 277 by that same verified linkage.

## Screenshot verdict

PASS, read from shots/iter-06.png at 1280x900: the chain reads as one linked line of blocks with drawn link lines; the six full blocks read as low Slab stacks with distinct derived forms; the compressed run is labelled in place; all hash and prev labels are legible on their own lines with no overlap; nothing is clipped. A separate headless click test (not a deliverable) clicked RUN VERIFIER and confirmed the verdict element appears after the sweep with the exact PASS text; under prefers-reduced-motion the same click shows the verdict with no animation.

## CANNOT DO:

CANNOT DO: this page cannot show what any single record actually delivered: 274 records are present only as anonymous mini blocks, so the chain's integrity is visible but its contents are not.
