# CRITIC — the-chain

Facts re-verified by this crew before frame one (2026-11-29):
`python3 ~/workspace/selfport/gen_selfport.py --verify` → CHAIN PASS 280 / HASH PASS 280 / UUID PASS 840 / UNIQUE PASS 280 · VERDICT PASS 1680 / FAIL 0, exit 0. Independent spot check: prev of every record recomputed as sha256 of the previous raw line, 280/280 match. Typed list sourced at ~/workspace/mission_control/hub/PROTOCOL.md line 14. Block hashes read from deliveries.jsonl lines 1, 2, 3, 280.

## Round 1 — frames pulled: f030, f090, f119, f150, f179, f210, f235, f270, f299
Ranked problems:
1. (copy/discipline, beat 3, f179) The completed counter "280 / 280 RECORDS" rendered GOLD. Gold is reserved for verified marks (the sweep, the 0-failures landing); a record count is not a verification event. Fix: completed counter INK, counting state stays MUTED.
2. (geometry, minor, beat 1, f030) Wide empty band between the gloss and the record card at mid-beat; resolves as the sub-lines land (f059 checked in round 2 scope). Accepted: pacing matches the sibling film the-flow; no text is clipped or crowded.
No collisions, no clipped text, all text inside y in [60, 660]. Contrast sampled from palette on PAPER: INK 12.70:1, GOLD 8.02:1, TXEM 7.31:1, MUTED 6.19:1 — all text at or above 4.5:1.
Verdict: one more pass (fix problem 1).

## Round 2 — after fix, full re-render; frames pulled: f179 + pixel checks
- f179 re-read: counter now INK; pixel census of the counter region: 0 gold px, 1174 ink px.
- f235 pixel census: 1628 gold px in the "1680 CHECKS · 0 FAILURES" landing region — the landing is present and gold as designed.
- All other frames byte-stable in layout (single-color change in one beat-3 branch).
Verdict: SHIP.

Encode bar (measured after encode, ffprobe): see delivery report; MP4 libx264 crf 20 yuv420p 1280x720 12 fps; GIF 640w palette pass.
