<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: START-LOG.md
description: The first file of the somaco_protocol repo. Any agent (Muse, Grok, or other) resuming this build reads this file first, then PRD.md, then docs/MATHS.md. Append-only: new entries go at the bottom, dated, signed by the agent that wrote them.
project_id: SOMACO-PROTOCOL-REPO
category: log
tags: [start-log, resume, coordination]
created: 2026-11-29
version: 0.1.0
-->

# START LOG — somaco_protocol

## What this repo is

The public, visual, self-decoding presentation of the SoMaCo UUID protocol (IMBUUID):
the PRD, the maths, the fractal encoding work, the infographics, the motions, and a page
that carries its own UUID, whose child sections carry child UUIDs, so that any agent
handed the decode prompt can resolve the page back into the registry it came from.

Founder directive: 2026-11-29 21:09 PT, Sam Stave, main chat. The text-heavy page at
build.somacosf.com is superseded in form (not in record): graphics and motions lead,
the protocol is shown at full depth, nothing is simplified into falsehood.

## Read order for any resuming agent

1. This file.
2. `PRD.md` — what is being built and why.
3. `docs/MATHS.md` — the protocol maths, from primary sources.
4. `docs/PAGE-UUID.md` — the recursive page encoding and the agent decode prompt.
5. The arm briefs in `arms/` — who built what, from which sources, at which grade.

## Laws in force (founder's, non-negotiable)

- NO LIES, NO EXTRAPOLATIONS. Every claim carries the grade its evidence supports.
  A number is dereferenced from its artifact in the same act it is printed.
- AUGMENT, NEVER OVERWRITE. Prior versions are carried forward; corrections land at
  equal prominence to the claim they replace.
- MINTING IS PROVISIONAL. All UUIDs minted for this build are PROVISIONAL: production
  minting waits on the founder's three rulings (dialect pin, codetable revision, mint
  authority). Label every minted identifier PROVISIONAL wherever it appears.
- PUBLICATION IS THE FOUNDER'S TAP. This repo is built locally first. Pushing to
  GitHub, flipping any gist public, and redeploying build.somacosf.com each wait for
  his explicit word. Patent-PREP binds mechanism detail beyond what already stands
  on public estate surfaces (i3.somacosf.com is the public boundary reference).
- AVATAR ORIGINALS ARE SACRED. The octo-hex originals in ~/workspace/avatars/ are
  never deleted, overwritten, or recompressed. Byte-exact copies may be placed in
  assets/ with provenance; the originals do not move.
- PRIVATE STAYS PRIVATE. Trading lanes, family material, and the harvest log are
  counted where the census counts them and never itemized.

## State at start (2026-11-29 21:09 PT, verified by Witness)

- build.somacosf.com revamp LIVE: index sha 2fd0a1b0 (corrected build; T4 and the
  TurboQuant name removed per protocol-core grading), legacy page preserved at
  /ledger.html byte-exact, 6 hero assets carried.
- Estate census: SOM-DOC-10959 — 63 projects (54 public + 9 private counts-only),
  280 delivery records (chain PASS 1680/0, re-verified), 108 goal directories.
  Surface count (Vercel projects + domains) still being enumerated; do not print
  a surface number until vercel-census.md lands in ~/workspace/estate-presentation/.
- Source briefs (verified, on disk): ~/workspace/estate-presentation/{census,
  omarchy-live, single-executable, protocol-core, room-receipts}.md
- Protocol sources on disk: ~/workspace/gyst-foundations/ (facts.json, substrate
  tooling, gen_facts.py, poster + motion), the founder's proof gists (SECRET;
  readable via gh as SoMaCoSF; content is publication-held), i3 public surfaces.
- Protocol field layout (from substrate source, via protocol-core.md): type 12,
  namespace 12, ts/coords 24, version 4, fractal 12 (depth/domain/generation
  4+4+4), variant 2, provenance 4, sig 16, derived tail 42. CONST + RAND.
  Proofs CONFIRMED: T1 1,200/1,200 parity, 0 mismatches; T5 201,152 mints,
  0 collisions, 0 decode failures. T4 541,201 stands DEFECT-STATED on i3; do not
  print it as a clean proof.

## The octo (arms dispatched 2026-11-29 21:1x PT)

1. PRD — PRD.md
2. MATHS — docs/MATHS.md (gists + foundations + every relevant .md/.py on disk)
3. FRACTAL — docs/FRACTAL.md (surface-stable fractal dithering / diffusion /
   encoding / encryption, the lensing model, graphics evidence)
4. PAGE-UUID — docs/PAGE-UUID.md + the GIVE THIS PROMPT TO YOUR AGENT text
   (page title UUID + section child UUIDs + the full registry encoding, PROVISIONAL)
5. GRAPHICS — graphics/ inventory + assets/ byte-exact placements with provenance
6. INFOGRAPHICS — SVG plates + interactive HTML for the core sections
7. MOTIONS — MP4 + GIF explainers from beat sheets (motion studio discipline)
8. IDENTITY — docs/IDENTITY-AND-MAILBOXES.md (the identity repo, agent mailboxes,
   how other models join: Grok and others read this log and take arms)

## Coordination

- Identity repo: github.com/SoMaCoSF/muse-identity (the agent's own addressed home).
- Agent mailboxes: per-agent, append-only, in the coord tree of
  github.com/SoMaCoSF/imbuuid_itpm; Slack #coord (somaco_protocol workspace) is the
  live channel. ACK or it did not happen.
- This repo's GitHub home (when the founder taps the push):
  github.com/SoMaCoSF/somaco_protocol (does not exist yet at start).

## Log

- 2026-11-29 21:12 PT · Witness · Repo scaffolded locally; start log written FIRST
  per founder order; eight arms dispatched. Push held for founder tap.
- 2026-11-29 21:2x PT · Arm 1 (PRD) · PRD.md written: ELI-jr-engineer opening, two audiences, recursive page-UUID requirements (R4), per-section content requirements with named sources of truth, no-lies grading as acceptance criteria (A7), explicit out-of-scope (N8). Stamp SOM-DOC-UNASSIGNED. No push.
- 2026-11-29 21:2x PT · Arm 4 (PAGE-UUID) · docs/PAGE-UUID.md + AGENT-PROMPT.md written; codec RAN (substrate.py): page + 11 section UUIDs MINTED-PROVISIONAL and stranger-verified with hashlib alone (12/12 tails recompute). Mint script: docs/page-uuid-mint.py. Nothing pushed.
- 2026-11-29 21:2x PT · Witness (Arm 5, GRAPHICS) · Inventory complete: graphics/INVENTORY.md — 41 assets placed byte-exact into assets/ (sha256 source = copy, recorded per row) across hero / protocol anatomy / fractal / omarchy / estate / room; 16 found-not-placed entries with reasons (incl. the REJECTED Hunab Ku set and hash-named media-library uploads). Avatar originals untouched; copies only.
- 2026-11-29 21:17 PT · Witness (page-tree redraw) · graphics/page-tree.svg redrawn with the real minted values from docs/PAGE-UUID.md section 5: page node carries UUID 551efea8-49e0-8200-8c00-0275da8b7094 (PROVISIONAL) and all 11 child cards carry their full child UUIDs, SHA256 prefixes, GEN n · PROVISIONAL; DRAFT footer removed. Verified: XML well-formed + viewBox, no em/en dashes, gold = the page node only, other three plates byte-identical after regeneration, render read back at 1440. PLATES.md updated (table + addendum). Backups: graphics/gen_plates.py.bk-20261129-pagetree, graphics/page-tree.svg.bk-20261129-draft. No push.
- 2026-11-29 21:3x PT · Witness (motions follow-up render) · motions/fractal-descent and motions/decode RENDERED from BEATS.md sections 2 and 3 (PIL+ffmpeg, the-flow renderer discipline): fractal-descent.mp4 30.000 s 1280x720 362,527 B + .gif 640w 358,245 B; decode.mp4 25.000 s 1280x720 256,180 B + .gif 640w 292,500 B; ffprobe-verified, GIFs under 8 MB. UUIDs dereferenced verbatim from docs/PAGE-UUID.md section 5; fractal claims at FRACTAL.md grades (ordered Bayer, identity-derived; no payload decode depicted). Critic ledgers written per film (fractal: 2 rounds, band/depth label fixes in renderer; decode: SHIP round 1). No push.
- 2026-11-29 21:34 PT · Witness (interactive, ESTATE EXPLORER) · interactives/estate-explorer/ built: estate-explorer.html (32,387 B, one file, no CDN) renders the full Vercel census table as a hex field — 192 projects, filter by domain family + production state, search, click-for-detail, counts header recomputed in-page from the embedded data. Parse reconciles with the census headline on all 11 measures (192 / 162 / 101 / 56 / 5 / 178 / 5 / 2 / 7 / 94 / 98); one internal census disagreement reported in PLATE.md, not adjusted (Notes prose 13/24/14 domains for the three re-fetched projects vs 12/23/13 in the table; table total still 162). Verified: headless cell/filter probes + click check + two screenshots read back. Not deployed, no push.
- 2026-11-29 21:4x PT · Flagship coordinator · Grounding check: `cargo test` in ~/workspace/rustgis-sprite-stacking PASS 8/8 on final bytes (carve round-trip, determinism, slice geometry, render sanity). Flagship iteration engine dispatched: hi-res JS port of rustgis-sprite semantics, Kestrel weight class (single file ≤ 36,566 B), gallery under interactives/flagship/. No deploy, no push.
- 2026-11-29 21:3x PT · Motion arm (the-chain) · motions/the-chain BUILT: the delivery ledger as a hash chain (one line per delivery; prev = sha256 of the previous raw line; real hashes from deliveries.jsonl lines 1/2/3/280 on card; field grows to 280; typed chips DIRECTIVE/CLAIM/RECEIPT/SCORE/QUESTION per hub PROTOCOL.md line 14; gold verifier sweep lands 1680 CHECKS / 0 FAILURES). Verifier re-run by this crew: gen_selfport.py --verify PASS 1680 / FAIL 0 (CHAIN 280, HASH 280, UUID 840, UNIQUE 280). MP4 25.000 s 1280x720 240,348 B + GIF 640w 242,217 B, ffprobe-verified. Critic SHIP after 2 rounds (beat-3 counter gold demoted to INK, pixel-verified). Close carries the OWED backfill line (records after 2026-11-21). No push, no deploy.
- 2026-11-29 21:37 PT · Flagship coordinator · Prime amendment folded in: iteration 07 'the-descent' (Prime's thesis, interactive descent through the page UUID's layers) added to the batch; every gallery entry gains a builder-written CANNOT DO line. Engine (Phase 1) still in flight; amendment recorded in flagship NOTES.md and baked into Phase 2/3 briefs.
- 2026-11-29 21:4x PT · Witness (motion: journey-field) · Ambient BACKGROUND loop for build.somacosf.com rendered in motions/journey-field/ from BEATS.md (facts: MATHS.md, FRACTAL.md, PAGE-UUID.md): 36.000 s seamless, six strata (crystal bands 3/6/9/12 with facet counts 6/12/18/24, GeoHex add-only 1 to 7 to 49, identity-seeded ordered-Bayer dither, 128-bit field bar at true widths, five-station rail with one gold receipt flash, registry tree), zero text, every frame on page background #0b0e0d; seam pixel-proven (frame at p=1.0 identical to frame 0); MP4 300,190 B + GIF 756,272 B + poster.png (frame 0); critic SHIP after 2 rounds, ledger in motions/journey-field/critic.md; registered in the Motion Studio skill. NOT deployed and the page is untouched; integration behind the backdrop is a separate founder tap.
