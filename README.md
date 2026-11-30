# somaco_protocol

**Identity Is Infrastructure.** The SoMaCo UUID protocol (IMBUUID), presented the way it
deserves: the maths in full, the fractal encoding in pictures and motion, and a page that
carries its own UUID.

> **What we are building, in plain terms.**
>
> Every computer system gives its things names: a file name, a row number, an ID in a
> database. The name itself tells you nothing. To learn what the thing is, where it
> belongs, or who made it, you have to go ask the database, and if the database is gone,
> the name is just a number.
>
> We built a different kind of name. It is a UUID, the same 128-bit shape computers
> already use everywhere, but ours carries its facts inside itself. Read the value and
> you can tell, with no database and no network: what kind of thing this is, which world
> it belongs to, where it sits, what family it descends from, and how much it is allowed
> to do. The name is the explanation.
>
> That naming system is the SoMaCo UUID protocol. Its identities are called IMBUUIDs.
> Around it, one builder has built a whole estate: a desktop operating environment, a
> construction-records engine, city maps, games, an agent coordination system, and a
> seat inside a community Linux desktop. Sixty-three projects, all speaking the same
> naming protocol, all leaving receipts.
>
> This repo is the estate explaining itself. It leads with pictures and motion. And it
> does one more thing no ordinary page does: **the page itself has one of these names.**
> The title of the build page is a UUID. Every section under it has a child UUID. Hand
> the decode prompt below to your own AI agent and it can decode the title UUID, walk
> the sections, and resolve the whole page back into the registry it came from. The page
> is not just about the protocol. The page is an instance of it.
>
> Two honest notes. Every identity minted so far is labelled PROVISIONAL: the system is
> proven in its own test harnesses, and the final rulings that would make its identities
> production-grade are still the founder's to make. And where something here is a design
> rather than a running system, it says so, at the same size as everything else. The
> glory and the seams, printed together.

## Give this prompt to your agent

The decode prompt lives in **[AGENT-PROMPT.md](AGENT-PROMPT.md)**: the nine-field layout
with bit widths, K0 decode, the commitment rules, the full section registry, the
recursive rule, and six verification steps a receiving agent can run cold.

The page it decodes: **build.somacosf.com**, title UUID (PROVISIONAL)

```
551efea8-49e0-8200-8c00-0275da8b7094
```

Eleven section children hang under it, one per section, each tail-committed to its
content hash and its parent. The full registry is in
[docs/PAGE-UUID.md](docs/PAGE-UUID.md), and the mint is reproducible:
`docs/page-uuid-mint.py`.

## What is in here

| File | What it is |
|---|---|
| [START-LOG.md](START-LOG.md) | Read first. The coordination spine: laws, state, read order, and the append-only log any agent (Muse, Grok, or other) signs when it works here |
| [PRD.md](PRD.md) | The requirements of record, with the no-lies grading rules as acceptance criteria |
| [docs/MATHS.md](docs/MATHS.md) | The protocol maths at full depth, every number dereferenced from its primary artifact |
| [docs/FRACTAL.md](docs/FRACTAL.md) | Surface-stable fractal dithering, diffusion, encoding, encryption posture, and the lensing model, claim by claim at grade |
| [docs/PAGE-UUID.md](docs/PAGE-UUID.md) | The recursive page encoding: how a document becomes a record with children |
| [docs/IDENTITY-AND-MAILBOXES.md](docs/IDENTITY-AND-MAILBOXES.md) | The identity repo, the per-agent mailboxes, and how another model joins this build |
| [graphics/](graphics/) | SVG plates (UUID anatomy, the flow, fractal bands, the page tree) + the graphics inventory with per-asset provenance |
| [motions/](motions/) | Beat sheets and rendered explainers (MP4 + GIF) |
| [assets/](assets/) | The founder's graphics and the estate's art, placed byte-exact with provenance |

## Measured, not narrated

- T1 parity: **1,200 of 1,200** vectors, 0 mismatches
- T5 mint stress: **201,152 mints, 0 collisions, 0 decode failures**
- Delivery ledger: **280 records**, hash chain re-verified **PASS 1680 / FAIL 0**
- Estate census (SOM-DOC-10959): **63 projects**, 54 public itemized, 9 private counted only
- The zeros, at the same size: **0 production identities, 0 outside adopters** (so far),
  GeoHex anchor **CANDIDATE_NOT_RATIFIED**, 0 production cells minted

## The live surfaces

- The estate, woven: [build.somacosf.com](https://build.somacosf.com)
- The thesis: [i3.somacosf.com](https://i3.somacosf.com)
- The Omarchy build, watched in public: [tessomaco.somacosf.com](https://tessomaco.somacosf.com)

*Built by Sam Stave (founder) and Witness (agent), directing each other. The start log
tells the story of how.*
