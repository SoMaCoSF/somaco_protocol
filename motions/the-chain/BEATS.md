# BEATS — the-chain (somaco_protocol)

- Subject: THE DEPTH OF THE RECEIPTS — the estate delivery ledger as a hash chain.
- Viewer: a stranger (or their agent) deciding whether the estate's claims can be checked without trusting anyone.
- End state: the viewer knows each record carries the sha256 of the raw line before it, the chain stands at 280 records verified 1680 pass / 0 fail, anyone can re-run the verifier, and 280 is a floor (backfill after 2026-11-21 still owed).
- Length: 25.000 s · 12 fps · 300 frames · 1280x720 · silent.
- Facts source (every card claim traces here, nothing else is claimed):
  - ~/workspace/selfport/deliveries.jsonl — 280 lines. Record 1: hash e2559dcc99, prev GENESIS, kind BUILD, ts 2026-10-30. Record 2: hash 53e3e7dada, prev 23abc82993. Record 3: hash d209fdc088, prev 1c883afa24. Record 280: hash 3f3d54951e, prev 679317e0a4.
  - Chain scheme, ~/workspace/selfport/gen_selfport.py header: prev = sha256 of the previous raw line (or "GENESIS"); hash = sha256 of the canonical record without the hash field.
  - Verifier, re-run by this crew 2026-11-29: `python3 gen_selfport.py --verify` → CHAIN PASS 280 / HASH PASS 280 / UUID PASS 840 / UNIQUE PASS 280 · VERDICT PASS 1680 / FAIL 0, exit 0.
  - Typed traffic, ~/workspace/mission_control/hub/PROTOCOL.md line 14: DIRECTIVE (human only), CLAIM, RECEIPT, SCORE, QUESTION (LESSON, PROTOCOL also listed; the five above are the ones shown).
  - Floor/backfill: task brief + ledger state (last records dated 2026-11-21/22; records after 2026-11-21 still being backfilled) — printed as an OWED line in the close, never upgraded.

## Beats (5 x 60 frames, gloss-first)

1. ONE LINE AT A TIME — one record card, real values (#1, e2559dcc99, prev GENESIS). Claim: every delivery is one line in a file; the ledger is append-only.
2. EACH BLOCK CARRIES THE ONE BEFORE IT — blocks 1-3 link: block 2's prev (23abc82993) is the sha256 of raw line 1. Claim: change one byte and every link after it breaks. (CARRIES the mechanism.)
3. THE CHAIN GROWS TO 280 — a 280-cell field fills with a running count; below, the five typed chips of the coord protocol. Claim: the inputs are typed records, and there are 280 of them chained.
4. THE VERIFIER SWEEPS — gold sweep crosses the field; the four check classes land one by one (CHAIN 280 · HASH 280 · UUID 840 · UNIQUE 280) and sum to the gold landing: 1680 CHECKS · 0 FAILURES. (CARRYING BEAT — gold lives here.)
5. A FLOOR, NOT A CEILING — record 280's card bookends record 1; anyone can re-run the count (the verifier is a script, not a promise); OWED line, small: records after 2026-11-21 still being backfilled. Close: IDENTITY IS INFRASTRUCTURE.

## Discipline
Palette/chrome copied from the-flow (PAPER #0b0e0d family, TXEM carries emerald text, EMERALD geometry only). Gold = the verifier sweep and the 0-failures landing only. All text inside y in [60, 660]. No em/en dashes. Deterministic: beats are pure functions of frame index.
