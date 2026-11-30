<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: REGISTRY.md
description: The flagship iteration gallery registry: the gallery record and its seven iteration children, minted PROVISIONAL with the repo's page-uuid discipline, each child committing to its file's sha256 and its parent by hash. Reproduce with flagship-mint.py.
project_id: SOMACO-PROTOCOL-REPO
category: registry
tags: [flagship, gallery, registry, imbuuid, provisional]
created: 2026-11-29
version: 0.1.0
-->

# REGISTRY · the flagship iteration gallery

**Status of every identifier in this document: PROVISIONAL.** Production
minting waits on the founder's three rulings (dialect pin, codetable
revision, mint authority). These mints were made 2026-11-29 with the
estate's real codec (`~/workspace/substrate/substrate.py`) by
`flagship-mint.py` beside this file, and every one was verified in the
same run: K0 decode re-extracted, tail recomputed from the content
object, equality asserted. The run either prints this registry or
fails; it cannot print a wrong one silently.

## The gallery record

| Field | Value |
|---|---|
| name | `page:build/flagship` |
| UUID | `551efe5a-2fec-8200-8c00-034904b8940f` |
| parent | `550efe4c-3cb6-8000-8200-007f41bdf433` (site:build.somacosf.com) |
| decode | type 0x551 · ns 0xefe · depth 2 · domain 0 · gen 0 · prov 0x3 · sig 0 |
| manifest sha256 | `5a79a8a2cdeeabffb687102e86a28fd90c58e08d2ff2d947cc3566aca2c63471` |

One deliberate difference from the page mint (docs/PAGE-UUID.md),
stated openly: the page record commits to the page file's sha256. The
gallery record cannot do that, because the gallery file prints the
gallery's own UUID and a file cannot hash itself into its own mint.
The gallery content therefore commits to a **manifest hash**: sha256
over the canonical form of the sorted iteration entries (name, file,
sha256, bytes). The iteration files are bound into the gallery's tail
transitively, and each iteration child additionally carries its own
file's sha256 in its own content object.

```mermaid
flowchart TD
  SITE["site:build.somacosf.com · type 0x550<br/>550efe4c-3cb6-8000-8200-007f41bdf433"]
  GAL["page:build/flagship · type 0x551 · depth 2<br/>551efe5a-2fec-8200-8c00-034904b8940f<br/>PROVISIONAL"]
  SITE --> GAL
  GAL --> I1["01 estate-field · gen 1"]
  GAL --> I2["02 dossier-walk · gen 2"]
  GAL --> I3["03 de-slice · gen 3"]
  GAL --> I4["04 flow-rail · gen 4"]
  GAL --> I5["05 says-field · gen 5"]
  GAL --> I6["06 the-chain · gen 6"]
  GAL --> I7["07 the-descent · gen 7"]
  I1 -.->|"tail = low42(sha256(canon(content ∋ parent UUID)))"| GAL
  I7 -.->|"same commitment, every child"| GAL
```

## Mint discipline (same as docs/PAGE-UUID.md)

- type `0x551` (LAYER) for the gallery and its iterations: the code the
  live estate registry uses for pages under a site.
- namespace `0xefe` as a CONSTANT, observed in the registry's own
  records; carried, not explained.
- ts field: first 24 bits of sha256(canon(name)).
- fractal: gallery depth 2, iterations depth 3; domain 0; generation =
  iteration number 1..7, gallery 0.
- prov `0x3` (CLAUDE); sig 0 (no signal grade asserted).
- tail: low 42 bits of sha256(canon(content)); content names the
  parent, so a child's rand42 recomputes only from a content object
  that names its parent.

## The iterations (all PROVISIONAL)

| # | Slug | File | UUID | Bytes | Diff vs previous |
|---|---|---|---|---|---|
| 1 | estate-field | iterations/iter-01-estate-field.html | `551efe74-4084-8301-8c00-0241c5a1ea1a` | 19,167 | Opens the batch: breadth over depth, the whole census as a field of family forms. |
| 2 | dossier-walk | iterations/iter-02-dossier-walk.html | `551efebd-a280-8302-8c00-01b827dcc515` | 22,790 | Trades the field's breadth for one record at a time: the depth of a single dossier, walked through the whole registry tree. |
| 3 | de-slice | iterations/iter-03-de-slice.html | `551efe4c-6ef0-8303-8c00-038ae5c7d58d` | 15,236 | Stops walking records and opens one up: the page decomposed into its layers, then into its fields. |
| 4 | flow-rail | iterations/iter-04-flow-rail.html | `551efed9-485d-8304-8c00-00d1b8997213` | 22,626 | Adds time: a record in motion through the five stations, checked at the gate, receipted at the witness. |
| 5 | says-field | iterations/iter-05-says-field.html | `551efefe-00d0-8305-8c00-0016e17a184c` | 11,340 | Narrows to one family and one doctrine: places as stacks, occupants as gold-cap links, linked and never merged. |
| 6 | the-chain | iterations/iter-06-the-chain.html | `551efe79-5e77-8306-8c00-02e65c729a04` | 15,367 | Turns from the things to the proof about the things: the delivery ledger as one linked line of slabs, 280 records, sweep-verified 1680/0. |
| 7 | the-descent | iterations/iter-07-the-descent.html | `551efee7-d621-8307-8c00-022ac2ea95ef` | 14,761 | Prime's thesis: everything inside one identity, travelled downward from the page to the bits. |

Every file is a single self-contained HTML page, zero external assets,
at or under the 36,566-byte Kestrel budget (the exact size of
kestrel45.html). Byte counts are the files' real sizes at mint time;
change one byte of a file and its child's tail no longer recomputes,
which is the mechanism working.

## CANNOT DO · one line per iteration, written by its builder

The gallery is a workshop, not a trophy wall. Each line names what
that expression fails to express; the founder chooses the flagship
with these in view.

1. **estate-field:** A field of forms cannot show what any project does or whether it works: every stack is a shape derived from an identity, so the field teaches the estate's shape and scale but nothing about the state, quality, or truth of the work inside any family.
2. **dossier-walk:** The walk shows sixteen records one at a time, so the lineage it claims, parent committing to child by hash, is never visible as a structure: you see each node alone and must take the strip at the bottom on faith that the order is a tree.
3. **de-slice:** This page cannot make a slice into a section: the de-slice is a visual rhyme between two different decompositions of the page, and no arrangement of the stack turns its layers and its children into the same thing.
4. **flow-rail:** The rail shows a record being checked, but it cannot show the check itself: the ceiling comparison and the registry's refusal to resolve happen offstage, so the gate is a pause and a flash standing in for a verification the page never performs.
5. **says-field:** this field cannot show the occupant as its own living record: the occupant appears only as a gold cap and a census line, never as a stack with an address of its own standing beside the place it occupies.
6. **the-chain:** this page cannot show what any single record actually delivered: 274 records are present only as anonymous mini blocks, so the chain's integrity is visible but its contents are not.
7. **the-descent:** The Descent lets you travel the depth, but travel is not verification: the visitor descends through forms derived from the identifiers and never once recomputes a tail or a hash, so the one act that would make the commitment real, checking, is the one thing this piece only describes.

## Reproduce it

```
python3 ~/workspace/somaco_protocol/interactives/flagship/flagship-mint.py
```

Stdlib plus `~/workspace/substrate/substrate.py`. The script re-derives
every value above from the iteration files on disk and asserts decode
and tail equality for all eight records; exit 0 means the printed
registry and a fresh derivation agree. Machine-readable output of the
mint run used for this document: `registry-data.json` in this folder.
