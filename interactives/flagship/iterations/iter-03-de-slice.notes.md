# Iter 03 · The De-Slice · notes

- File: iterations/iter-03-de-slice.html
- Bytes: 15236 (wc -c, matches the footer printed in the page; limit 36566)
- Assets: zero external. Engine subset inlined: palette, splitmix64 Rng, seed, Volume, Page generator, sliceVolume, stack render with squash 0.75, symmetric centre, outline once on the finished stack. RNG call order untouched.
- Subject: page:build/index · 551efea8-49e0-8200-8c00-0275da8b7094 · type 0x551 · depth 2 · PROVISIONAL. Volume derived in page: 44 slices, footprint 52 by 60.
- States: A whole turning stack · B spacing animates 1.0 to 5.5 with the 11 section children listed in generation order with child UUIDs from PAGE-UUID.md section 5, all PROVISIONAL · C section 3 (schema) as nine field strata, widths proportional to bit widths summing to 128, values only where the doc gives them. Step buttons, progress rail, arrow keys. ?state=B and ?state=C honoured. prefers-reduced-motion renders states statically.
- Copy: no em or en dashes (grep verified, 0 hits). Gold #C9A227 only on the active rail step and the selected field band, plus the single gold bookmark tab the Page generator itself places.

## Screenshot verdicts

- shots/iter-03.png (State A, 1280 by 900, read): PASS after one fix. First capture had the stack drawn low with its base clipped by the canvas edge; the draw was recentred on the rendered canvas and the recapture shows the whole 44 sheet stack centred, gold tab visible, decode panel legible, nothing clipped.
- State B (captured to /tmp during verification, read): PASS. The same volume stands as clearly separated strata at spacing 5.5, and all 11 children print in generation order with full UUIDs, none clipped.
- shots/iter-03-c.png (State C via ?state=C, read): PASS. Nine bands legible with field name, bit width, and recorded value; the fractal band carries the gold selection mark; side panel gives the schema child UUID and totals the widths to 128 bits.

CANNOT DO: This page cannot make a slice into a section: the de-slice is a visual rhyme between two different decompositions of the page, and no arrangement of the stack turns its layers and its children into the same thing.
