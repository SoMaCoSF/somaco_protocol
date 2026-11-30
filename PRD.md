<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: PRD.md
description: Product requirements for the somaco_protocol repo and its page — the public, visual, self-decoding presentation of the SoMaCo UUID protocol (IMBUUID). Defines the ELI-jr-engineer opening, the two audiences, the recursive page-UUID requirement, per-section content requirements with named sources of truth, the no-lies grading rules as acceptance criteria, and the explicit out-of-scope list.
project_id: SOMACO-PROTOCOL-REPO
category: prd
tags: [prd, imbuuid, page-uuid, self-decoding, requirements]
created: 2026-11-29
version: 0.1.0
-->

# PRD — somaco_protocol

**Status:** requirements of record for this build. Read `START-LOG.md` first; this file is second in the read order. Founder directive of record: 2026-11-29 21:09 PT, Sam Stave, main chat. Everything in this PRD is subordinate to the laws in the start log; where this file and the start log disagree, the start log governs.

```mermaid
flowchart TD
  H[Human viewer<br/>motion + graphics first] --> PAGE[The page<br/>visual, self-decoding]
  A[Agent reader<br/>handed the decode prompt] --> PAGE
  PAGE --> UUID[Page title UUID<br/>PROVISIONAL]
  UUID --> SEC[Section child UUIDs<br/>each names its parent]
  SEC --> REG[Registry encoding<br/>the page resolves back to its records]
  SRC[Sources of truth<br/>census · protocol-core · MATHS · FRACTAL<br/>PAGE-UUID · deliveries.jsonl · registry.json] --> PAGE
  LAWS[No-lies grading<br/>PROVISIONAL labels · founder-tap gates] --> PAGE
  PAGE -.->|publication waits| TAP[Founder tap<br/>push · gist flip · redeploy]
```

---

## 1. The opening (ELI-jr-engineer)

*This text leads the README and the page, verbatim or near-verbatim. Plain words, no jargon that is not immediately explained, no claim in it that the rest of the page does not prove.*

> **What we are building, in plain terms.**
>
> Every computer system gives its things names: a file name, a row number, an ID in a database. The name itself tells you nothing. To learn what the thing is, where it belongs, or who made it, you have to go ask the database, and if the database is gone, the name is just a number.
>
> We built a different kind of name. It is a UUID, the same 128-bit shape computers already use everywhere, but ours carries its facts inside itself. Read the value and you can tell, with no database and no network: what kind of thing this is, which world it belongs to, where it sits, what family it descends from, and how much it is allowed to do. The name is the explanation.
>
> That naming system is called the SoMaCo UUID protocol. Its identities are called IMBUUIDs. Around it, one builder has built a whole estate: a desktop operating environment, a construction-records engine, city maps, games, an agent coordination system, and now a seat inside a community Linux desktop. Sixty-three projects, all speaking the same naming protocol, all leaving receipts.
>
> This page is the estate explaining itself. It leads with pictures and motion, because that is how people actually take things in. And it does one more thing no ordinary page does: **the page itself has one of these names.** The title of this page is a UUID. Every section under it has a child UUID. At the top of the page is a short prompt you can hand to your own AI agent; the agent can decode the title UUID, walk the sections, and resolve the whole page back into the registry it came from. The page is not just about the protocol. The page is an instance of it.
>
> Two honest notes before the pictures. Every identity minted so far is labelled PROVISIONAL: the system is proven in its own test harnesses, and the final rulings that would make its identities production-grade are still the founder's to make. And where something on this page is a design rather than a running system, the page says so, at the same size as everything else. That is the deal: the glory and the seams, printed together.

Requirements the opening imposes on everything below it:

- **R1.1** The README and the page both open with this telling (or a founder-approved revision of it), before any technical content.
- **R1.2** Nothing in the opening may outrun the evidence graded in section 7 of this PRD. If a sentence in the opening cannot be pointed at a proof, a source file, or a stated seam, the sentence comes out.
- **R1.3** The opening names the two honest notes (PROVISIONAL minting; designs labelled as designs) at full size. They are part of the pitch, not a footnote.

## 2. What is being built

Two deliverables, one repo:

1. **The repo** (`somaco_protocol`, local first): the PRD, the maths, the fractal encoding work, the page-UUID specification and decode prompt, the graphics and infographics and motions, the identity-and-mailboxes document, and the arm briefs, with `START-LOG.md` as the append-only coordination spine any agent (Muse, Grok, or other) reads to resume the build.
2. **The page**: the visual successor to the text page now live at build.somacosf.com (index sha 2fd0a1b0 at build start; legacy preserved at /ledger.html). The new page supersedes the old one **in form, not in record**: graphics and motions lead, text supports, and every factual line in the old page either survives at its graded strength or is corrected at equal prominence. Redeploying build.somacosf.com with the new page is a separate founder tap (section 8).

## 3. Audiences

### 3.1 Humans: motion and graphics first

- **R3.1** The page leads with motion and graphics. A first-time human viewer must be able to get the premise (section 1) from the opening motion and the first infographic without reading a paragraph.
- **R3.2** Every core concept gets a visual form: an infographic plate, an interactive, or a motion. Text is the caption and the receipt, never the lead medium. The current text page's failure mode (total text-heaviness, per the founder directive) is the defect this build exists to fix.
- **R3.3** Graphics the founder has supplied are included across the fields they belong to (identity/crest material, protocol diagrams, estate art), placed by the graphics arm with provenance recorded per asset. Avatar originals are never modified, recompressed, or moved; byte-exact copies only, per the start log.
- **R3.4** Published-copy discipline holds on the page: gloss-first (the first line of any card or section states what the thing means; receipts second), stoic scientist delivery, superlatives to a minimum, no limitation language in primary copy (gaps and seams live in the graded sections, where they are stated as facts, not as apologies).

### 3.2 Agents: the page must be decodable

- **R3.5** The page is written for a second reader who is not human: an AI agent handed the decode prompt (section 4). Every structural claim the page makes about itself (its title UUID, its section children, its registry) must be machine-checkable from artifacts in this repo, not from prose.
- **R3.6** The decode path must work for an agent with no estate context: the prompt plus the public registry encoding must be sufficient to resolve the page title UUID, enumerate the section children, and state what each section is, in the protocol's own terms.
- **R3.7** Agent participation in the build itself is a designed surface: `docs/IDENTITY-AND-MAILBOXES.md` documents the identity repo (github.com/SoMaCoSF/muse-identity), the per-agent append-only mailboxes in the coord tree of github.com/SoMaCoSF/imbuuid_itpm, and the resume protocol (read START-LOG, take an arm, ACK). Other models (Grok and others) join by that document, not by folklore.

## 4. The recursive page-UUID (core requirement)

The page does not merely describe the protocol; it is encoded in it. Specification detail lives in `docs/PAGE-UUID.md` (arm 4); this section states the requirements that document must satisfy.

- **R4.1 Page title UUID.** The page carries exactly one title UUID, minted under the estate substrate rules, labelled **PROVISIONAL** everywhere it appears (page, README, repo docs, any graphic that renders it). It is the page's identity: type, namespace, and placement readable from the value itself.
- **R4.2 Section child UUIDs.** Each top-level section of the page carries a child UUID whose lineage names the page title UUID as its parent, the same parent-naming discipline the live registry already validates (one root, every parent resolves, no cycles). A section's child UUID is a substance of the whole premise: the part is addressed in the same system as the whole, at the next fractal depth.
- **R4.3 The registry encoding.** The repo carries the full registry encoding for the page: the records for the title and every child, with type, namespace, fractal placement (depth/domain/generation), provenance, and parent, in a form an agent can consume without scraping the page's HTML. The page and the registry must agree; where they disagree, the registry is corrected or the page is, and the correction is logged in START-LOG.
- **R4.4 The decode prompt.** The page opens (after the ELI telling, before the technical sections) with a block headed **"GIVE THIS PROMPT TO YOUR AGENT"** containing a self-contained prompt that teaches the receiving agent: (i) the field layout of the identifier (type 12, namespace 12, timestamp/coordinates 24, version 4, fractal 12 as depth/domain/generation 4+4+4, variant 2, provenance 4, sig 16, derived tail 42); (ii) how to decode the page's title UUID field by field; (iii) how to walk from the title to the section children and back; (iv) the K0 rule: reading is local and free, the registry issues and never resolves, and an address is not a credential. The prompt must state that all identities it decodes are PROVISIONAL.
- **R4.5 Recursion is demonstrated, not asserted.** At least one infographic and one motion show the recursion directly: page → sections → registry → back to page, each level an identifier decoding the next. The fractal field's depth value must visibly change between the title and its children.
- **R4.6 Honesty of the encoding.** The page-UUID is an encoding *of this page's structure* under the protocol's rules. It must not be described as a cryptographic proof of the page's content, a production identity, or a registry authority beyond what the records state. Decode proves structure and lineage; it does not mint trust. Where the encoding is a construction over the current (provisional) dialect, it says so.
- **R4.7 Dialect discipline.** The encoding uses the substrate frame as documented in `docs/MATHS.md` from primary sources. Any place the page encoding extends or profiles the frame is named as an extension in `docs/PAGE-UUID.md`, never silently folded into the protocol's claims.

## 5. Content requirements, by section

Each section below names its content requirement and its source of truth. **A section may only print what its named source supports, at the grade the source gives it.** The arm briefs live in `arms/`; the estate-presentation briefs remain the upstream record.

| # | Section | Requirement | Source of truth |
|---|---|---|---|
| 00 | Opening + agent prompt | The ELI telling (§1), then the GIVE THIS PROMPT block (R4.4). | This PRD §1; `docs/PAGE-UUID.md` |
| 01 | The Premise | Identity as a property of the thing, not a lookup. One protocol across all materials. | `~/workspace/sites/build/index.html` §01 (graded text of record); census gloss for IMBUUID |
| 02 | The Flow | Record → typed identity → gate → witness → surface. Receipt at every exit. | `index.html` §02; census (coordination spine, Board rows) |
| 03 | The Schema / Maths | The nine-field layout with bit widths; CONST + RAND; 2^116 span across 2^24 classes; K0 decode; registry issues, never resolves; ceilings narrow monotonically; lineage in the addresses. | `docs/MATHS.md` (arm 2, from `~/workspace/substrate/`, `~/workspace/gyst-foundations/facts.json`, the founder's gists, i3 public surfaces) |
| 04 | The Proofs | T1 parity and T5 cells at PROVEN; T4 at DEFECT-STATED (see §7). The zeros at the same size: 0 production identities, 0 outside adopters. | `~/workspace/estate-presentation/protocol-core.md` §5, §8; facts.json (SOM-DOC-10517) |
| 05 | The Fractal (full segment) | Surface-stable fractal dithering / diffusion / encoding / encryption, and the lensing model: how identity renders at depth, how a surface stays stable while its substrate is fractal, how zoom is descent into addressed children. A full segment, not a card. | `docs/FRACTAL.md` (arm 3, from graphics evidence + substrate sources) |
| 06 | The Page UUID | The recursion of §4 shown on the page itself: title UUID, section children, the registry encoding, the decode walk. | `docs/PAGE-UUID.md`; the repo registry encoding file |
| 07 | Omarchy Live | Plugin-first as the primary desktop story; the Tessera bridge at v0.10.0; station-aware panels; the Infomarchy tie-in; the seat as an honest stub; the fork frozen, not deleted; device-proven claims separated from owed device proof. | `~/workspace/estate-presentation/omarchy-live.md` (SOM-DOC-10951, 10956, 10957 behind it) |
| 08 | One Executable | Packaging as a function of the protocol: pack(record) → artifact, identity in the footer, signing as a required stage, ITPM Verify as first landing. Make App credited (MIT, © 2026 GoldRock AI) as the harvested pattern, at READ-ONLY grade: nothing was exercised at runtime. | `~/workspace/estate-presentation/single-executable.md` (harvest SOM-DOC-10950) |
| 09 | The Estate | All 54 public projects, gloss-first, by the twelve census families; the 9 private projects counted, never itemized; counts printed only at settled grains (63 projects · 280 deliveries · 108 goal workstreams). **No surface count prints until the Vercel census lands.** | `~/workspace/estate-presentation/census.md` (SOM-DOC-10959) |
| 10 | The Proof | The delivery ledger: 280 records, chain PASS 1680 / FAIL 0 (re-verified 2026-11-29), parked and rejected records retained; the backfill seam for Nov 22–29 printed at the same size as the count. | `~/workspace/estate-presentation/room-receipts.md` §1–2; `~/workspace/selfport/deliveries.jsonl` + `gen_selfport.py --verify` |
| 11 | The Room | The 2026-11-29 validation receipts, dated, with provenance: Mastracci (meet 2026-11-30), Nix, Bertholomus AI; contest context (100 finalists from 6,000+ plugins; Station #1; Infomarchy #7). Screenshot-sourced quotes carry that flag in the working copy and govern any edit. | `~/workspace/estate-presentation/room-receipts.md` §3 |
| 12 | The DNA | The four principles: identity is infrastructure; claims in, receipts out; nothing graded above its evidence; augment, never overwrite. | `index.html` §10; start log laws |
| 13 | Identity & Mailboxes | How agents (including other models) are addressed, hold mailboxes, and join the build; the identity repo; ACK discipline. | `docs/IDENTITY-AND-MAILBOXES.md` (arm 8) |
| 14 | The Door | Live surfaces, one link each. | `index.html` §11; census links |

### 5.1 Media requirements (cross-cutting)

- **R5.1 Triple-ship.** Every infographic ships as three artifacts in the same run: interactive HTML, motion (MP4 + GIF), and SVG. No infographic is done until all three exist (estate law, 2026-10-11).
- **R5.2 Motions for major constructs.** The premise, the flow, the recursion (§4), and the fractal segment (§05) each get a motion (MP4 + GIF) built under motion-studio discipline from a beat sheet. Humans reply to motions; the motions are the page's front door.
- **R5.3 Founder-supplied graphics.** Included in the fields they belong to, inventoried by the graphics arm with per-asset provenance (source, byte-exactness, placement). No supplied graphic is altered, recompressed, or re-cropped without the founder's word.
- **R5.4 Visual identity.** Dark matte surfaces only; gold (#C9A227) marks live/active/selected and nothing else; the octopus crest and the UUID-128-as-crystal mark (fractal bands 3/6/9/12) are the brand carriers. Density in any visual is a statistic and is captioned as one; no physical metaphor for a system that is math.
- **R5.5 Interactives.** At least the schema decoder (type a UUID, see its fields) and the station/workspace decoder pattern from the tessomaco page are interactive, in-page, no external dependencies that can rot.

## 6. Repo structure requirements

- **R6.1** `START-LOG.md` stays first and append-only. Every arm appends its landing: what was built, from which sources, at which grade, signed and dated.
- **R6.2** Layout: `PRD.md` (this file), `README.md` (opens with §1 + the agent prompt block), `docs/` (MATHS, FRACTAL, PAGE-UUID, IDENTITY-AND-MAILBOXES), `arms/` (the eight arm briefs), `graphics/` (inventory + provenance), `assets/` (byte-exact placements), `infographic/` (triple-shipped plates), `motion/` (MP4 + GIF + beat sheets), the page source, and the page registry encoding file.
- **R6.3** Docs standard: every `.md` created for this repo carries a Ghost Catalog header (SOM-DOC-UNASSIGNED until Prime assigns stamps; uniqueness-grep across .md/.mmd/.svg before any assignment is recorded in `~/workspace/STAMP-LEDGER.md`) and at least one mermaid diagram, which is the source of truth for its figure.
- **R6.4** The repo builds and reads with no network dependency: an agent resuming from a cold clone plus the start log can find every source this PRD names, or the path that leads to it.

## 7. Acceptance criteria — the no-lies grading rules

The build is accepted only when every criterion below passes, checked against the artifacts, not against anyone's summary of them.

- **A7.1 Dereference before print.** Every number on the page or in the README was read from its artifact in the same working session that printed it. No number travels from a prior summary, a memory, or another page's prose.
- **A7.2 Grades travel with claims.** Every load-bearing claim carries the grade its evidence supports, in the estate vocabulary: PROVEN (measured, reproduced), LIVE (serving now, checked), BUILT (exists, verified as built), EXERCISED vs READ-ONLY (for harvested work), UNVERIFIED (named as such). VM proof is never stated as device proof; OMEN machines are the acceptance authority for device claims.
- **A7.3 The proof table stands exactly as graded.** T1: 1,200/1,200 parity, 0 mismatches — PROVEN. T5: 201,152 mints, 0 collisions, 0 decode failures — PROVEN. T4: 541,201 preimages — **DEFECT-STATED** (hex objects 0x341 are not K0-recoverable under the current packing); T4 never prints as a clean proof anywhere in this repo.
- **A7.4 The zeros print at the same size.** 0 production identities (all minting PROVISIONAL pending the founder's three rulings: dialect pin, codetable revision, mint authority), 0 outside adopters, GeoHex anchor CANDIDATE_NOT_RATIFIED with 0 production cells minted. A page that prints its proofs and hides its zeros fails acceptance.
- **A7.5 PROVISIONAL labels.** Every UUID minted for this build (page title, section children, registry records, any ID rendered in a graphic or motion) is labelled PROVISIONAL at every appearance. An unlabelled minted ID anywhere in the deliverable fails acceptance.
- **A7.6 Unsettled counts stay unsettled.** The surface grain (Vercel projects + domains) prints nothing until `~/workspace/estate-presentation/vercel-census.md` lands and is read. The registry's 87 records are never printed as the surface count. Settled grains print with sources: 63 projects (54 public + 9 private counts-only), 280 delivery records, 108 goal directories.
- **A7.7 Known seams stay printed.** The acceptance checklist names them so no editor "cleans them up": the delivery-ledger backfill owed for Nov 22–29 (records #281+); v0.10.0 device proof owed on omen-02 (Station group, per-station state, Update button against the next real release); Station install on omen-02 unconfirmed and the Tessera widget on Station's bar unproven; GPU serving blocked on the CUDA toolkit (the proven Tessera run is CPU); the Imbue seat is a stub with a correct contract and summons no deck; the Infomarchy upstream contribution is drafted and tested, **unsent**; Make App's mechanism is READ-ONLY (nothing exercised at runtime; the Tier 2 exercise is owed and founder-tapped).
- **A7.8 Quotes carry provenance.** Room quotes print only as the room-receipts brief grades them; screenshot-sourced quotes are flagged in the working copy, and no quote is strengthened, completed, or re-attributed in editing. Truncated quotes stay visibly truncated.
- **A7.9 Corrections at equal prominence.** Any claim found wrong after landing is corrected at the same size and placement as the original, in the same act, in the page, the README, and the start log. Superseded numbers are struck, not quietly replaced.
- **A7.10 The decode walk verifies.** Acceptance includes an agent (not the one that built the encoding) executing the GIVE THIS PROMPT instructions cold: decode the title UUID field by field, enumerate the section children from the registry encoding, and confirm each child's parent resolves to the title. If the walk fails, §06 and the prompt are not done.
- **A7.11 Augment check.** Before any redeploy, the new file set is diffed against the live one; every missing legacy file is a stop. /ledger.html and the carried hero assets survive any build.somacosf.com redeploy byte-exact.

## 8. Explicitly NOT in scope

- **N8.1 No production minting.** No identity in this build is production. Minting authority, dialect pin, and codetable revision remain the founder's three open rulings; this build neither makes nor pre-empts them.
- **N8.2 No publication without the founder's tap.** No push to GitHub (the repo's GitHub home, github.com/SoMaCoSF/somaco_protocol, does not exist until he taps its creation), no gist flipped public, no redeploy of build.somacosf.com, no PR sent (including the Infomarchy upstream contribution), no post in his voice. Drafts and local builds only.
- **N8.3 No private lanes itemized.** Trading lanes, family material, the harvest log, and employment internals are counted where the census counts them (9 private projects, 4 families) and never named, described, or linked.
- **N8.4 No mechanism past the public boundary.** Patent-PREP binds: mechanism detail goes no further than what already stands on public estate surfaces, with i3.somacosf.com as the boundary reference. Claims may be stated the way i3 states them; the machinery behind them is not this repo's content. (Open decision for the founder, flagged by the protocol-core arm: the TurboQuant name and the KV-address framing for sig(16) appear on no current public surface. Including them is a new public step and rides the same publication tap as the page itself; until he rules, page copy stays inside the published sig(16) framing.)
- **N8.5 No new claims about third parties.** Tessera, Station, Infomarchy, Make App, and Omarchy are described only at the grades their briefs establish (source-read at pins, licenses verified, device facts as measured). No partnership, endorsement, or adoption is implied beyond the receipts in the Room.
- **N8.6 No seat-repo action.** The imbue-seat staging fix is not synced to its public repo; that go-ahead has not been given and this build does not touch `imbue-seat-repo`.
- **N8.7 No ledger backfill.** Records #281+ are owed and named as owed; writing them is a separate act under the GAPFILL discipline (backup first, appends via the tool), not part of this build.
- **N8.8 No overwrite of the record.** The text page, the classic i3 page, the fork, and every prior artifact named in the briefs are preserved. This build adds a form; it does not retire evidence.

## 9. Open decisions (founder's, surfaced not settled)

1. Publication taps: repo creation/push, page redeploy, gist posture. (§8.2)
2. TurboQuant name + KV-address framing on a public surface. (§8.4)
3. The three mint rulings that would retire the PROVISIONAL labels. (§8.1)
4. Surface count: prints when the Vercel census lands; no decision needed, only the artifact. (§7.6)

## 10. Source map for this PRD

- `~/workspace/somaco_protocol/START-LOG.md` — laws, state at start, arm roster, read order.
- `~/workspace/estate-presentation/census.md` — SOM-DOC-10959: counts by grain, 54 public projects by family, private counts-only, open seams.
- `~/workspace/estate-presentation/omarchy-live.md` — plugin-first pivot (SOM-DOC-10951), Tessera bridge v0.10.0, seat, frozen fork, honest seams.
- `~/workspace/estate-presentation/single-executable.md` — Make App harvest (SOM-DOC-10950), pack(record) → artifact, grading key.
- `~/workspace/estate-presentation/protocol-core.md` — field layout, K0, ceilings, proofs (T1/T5 PROVEN, T4 DEFECT-STATED), GeoHex anchor state, sig(16) framing, the published zeros.
- `~/workspace/estate-presentation/room-receipts.md` — ledger verification (280 records, PASS 1680/0), backfill owed, Room receipts with provenance grades.
- `~/workspace/sites/build/index.html` — the live text page this build supersedes in form; sections §01–§11 are the content baseline.
