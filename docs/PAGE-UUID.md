<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: PAGE-UUID.md
description: The recursive page encoding — the build.somacosf.com presentation page as an IMBUUID record, its eleven sections as child records whose tails commit to the parent, the full section registry printed so the page encodes its own table of contents into the identifier tree. All mints PROVISIONAL.
project_id: SOMACO-PROTOCOL-REPO
category: protocol
tags: [page-uuid, imbuuid, lineage, registry, recursion, k0-decode]
created: 2026-11-29
version: 0.1.0
-->

# PAGE-UUID — the page is a record

**Status of every identifier in this document: PROVISIONAL.** Production
minting waits on the founder's three rulings (dialect pin, codetable
revision, mint authority). These mints were made 2026-11-29 with the
estate's real codec, `~/workspace/substrate/substrate.py`, by the script
beside this file (`docs/page-uuid-mint.py`), and every one was verified
in the same run: K0 decode re-extracted, tail recomputed from the
content object, equality asserted. The run either prints this registry
or fails; it cannot print a wrong one silently.

## 1. The design in one paragraph

A page on this estate is not a file that happens to have an address.
The page **is** a record: it carries an IMBUUID, struck from its
canonical name and its content hash, under the site record that already
names it in the estate registry. Each of its eleven sections is a child
record under the page. A child's identifier is not merely *filed*
under its parent — its 42-bit tail is derived from a content object
that **contains the parent's UUID**, so the child carries a hash
commitment to its parent inside its own bits. Print the registry —
section id, title, child UUID, content hash — and the page has encoded
its own table of contents into the identifier tree: hand an agent the
page UUID and the decode rules (see `AGENT-PROMPT.md`) and it can walk
the tree, verify each child's parentage from the child's own tail, and
check each section's text against its printed hash. The same shape
repeats at every scale of the estate: the estate root names sites,
sites name pages, pages name sections, sections name the records they
present. That is the recursion this document specifies and performs.

```mermaid
flowchart TD
  ROOT["estate:somacosf<br/>550efe7c-aa06-8000-8200-03d4304b98db<br/>registry root record"]
  SITE["site:build.somacosf.com · type 0x550<br/>550efe4c-3cb6-8000-8200-007f41bdf433<br/>registry record, LIVE-200"]
  PAGE["page:build/index · type 0x551 · depth 2<br/>551efea8-49e0-8200-8c00-0275da8b7094<br/>PROVISIONAL, minted for this build"]
  ROOT --> SITE --> PAGE
  PAGE --> S1["§1 premise · gen 1"]
  PAGE --> S2["§2 flow · gen 2"]
  PAGE --> S3["… §3–§10 · gen 3–10"]
  PAGE --> S11["§11 door · gen 11"]
  S1 -.->|"tail = low42(sha256(canon(content ∋ parent UUID)))"| PAGE
  S11 -.->|"same commitment, every child"| PAGE
```

## 2. Where the page already stood

The page did not arrive anonymous. The estate registry
(`~/workspace/sites/estate-map/imbuuid/registry.json`, read 2026-11-29)
already carries:

| Record | UUID | Kind / type | Parent |
|---|---|---|---|
| estate:somacosf | `550efe7c-aa06-8000-8200-03d4304b98db` | SITE / root | none |
| site:build.somacosf.com | `550efe4c-3cb6-8000-8200-007f41bdf433` | SITE / site | estate root |

The registry's page shape is also already proven in its own records:
`page:geohex/index` (type 0x551, kind LAYER) sits under
`site:geohex.somacosf.com` (type 0x550). This build follows that shape
exactly: the presentation page is minted as a LAYER (0x551) under the
existing build site record, and the sections as LAYER children under
the page. No new type code was invented; the codetable in use is the
registry's own.

## 3. Field decisions, each with its grade

Layout (R1 SS0, from `substrate.py`): type(12) | ns(12) | ts(24) |
ver=8(4) | fractal(12) = depth(4)+domain(4)+generation(4) |
variant=0b10(2) | prov(4) | sig(16) | rand(42).

| Field | Value | Basis |
|---|---|---|
| type | `0x551` (1361) | The registry's in-use LAYER code for pages. Dereferenced from registry records. |
| ns | `0xefe` (3838), constant | The namespace value observed in every sampled registry record. Label folds tested (`somacosf`, `estate`, `registry`, `estate:somacosf`, `somacosf.com`, `imbuuid`, `gyst`, `somaco`) do **not** reproduce it; it is carried as the registry's constant and claimed as nothing more. |
| ts | first 24 bits of sha256(canon(name)) | This build's determinism convention: anyone can recompute the field from the canonical name alone. The ts slot is a field; units are lane data, and no time claim is made for these values. |
| fractal, page | depth 2, domain 0, generation 0 | Depth convention of this tree: estate root 0, site 1, page 2, section 3. Domain 0: no ratified codetable assigns a domain nibble to documents, so none is asserted. |
| fractal, sections | depth 3, domain 0, generation = index 1..11 | Generation carries the section's position in the page, readable from the identifier alone. |
| prov | `0x3` (CLAUDE) | `substrate.py`'s PROV table: the minting authority path of this agent run. |
| sig | `0` | The sha256-low42 tail discipline sets sig to 0. Zero here means **no signal grade is asserted** for these records; it is not a grade of 0 quality. |
| rand (tail) | low 42 bits of sha256(canon(content)) | The substrate's `sha256-low42` tail (selfown/mailbox discipline). Content includes the parent UUID — see §4. |

This build's mint discipline differs from the registry generator's
visible one (registry records carry prov 0 and sig 0x8000) in prov and
sig only. Both are PROVISIONAL, both decode under the same K0 field
extraction, and the difference is stated rather than smoothed over.

## 4. Lineage by hash: how a child carries its parent

Estate law: a forked or derived record keeps its lineage — the child
carries the parent hash, and the parent stays visible. Here that law
is arithmetic, not bookkeeping. Each mint's content object is:

- page: `{kind, name, parent: <site UUID>, title, url, page_sha256, mint}`
- section: `{kind, name, parent: <page UUID>, section, title, sha256, mint}`

and the identifier's tail is `low42(sha256(canon(content)))` — canonical
JSON (sorted keys, compact separators, raw UTF-8), hashed once, low 42
bits taken. Consequences, each checkable by a stranger:

1. **Parent commitment.** Recompute the tail from a content object
   naming any other parent and it will not match the child's rand
   field. The child cannot be re-filed under a different parent
   without its identifier changing.
2. **Content commitment.** The section content object carries the
   sha256 of the section's exact source text; the page content object
   carries the sha256 of the whole page file. Change one byte of a
   section and its printed hash fails; change the registry's claim
   about the hash and the child's tail fails.
3. **Name commitment.** The ts field derives from the canonical name,
   so the name is committed in two independent fields.

What this does **not** do is stated at the same size in §7.

## 5. The registry

Page file: `~/workspace/sites/build/index.html` as built 2026-11-29
(40,824 bytes; the corrected build, sha of deployment 2fd0a1b0).
Whole-page sha256:
`4e5c76272fc6c6793d063856e5adfe3868e77625852980af911a8af87533aa20`

**Page record (PROVISIONAL):**

| Field | Value |
|---|---|
| name | `page:build/index` |
| UUID | `551efea8-49e0-8200-8c00-0275da8b7094` |
| parent | `550efe4c-3cb6-8000-8200-007f41bdf433` (site:build.somacosf.com) |
| decode | type 0x551 · ns 0xefe · ts 0xa849e0 · ver 8 · depth 2 · domain 0 · gen 0 · prov 0x3 · sig 0 |

**Section registry (all PROVISIONAL).** Content hash = sha256 of the
section's exact source block in the page file, from `<section id="…">`
through `</section>` inclusive, UTF-8 bytes.

| # | Section id | Title | Child UUID | Content sha256 |
|---|---|---|---|---|
| 1 | premise | THE PREMISE | `551efe63-a5b9-8301-8c00-0236babb70f2` | `95e5de6e9551c676c0665b57009bd6ab8e2448e6db8a612488aae4ce8d5435ca` |
| 2 | flow | THE FLOW | `551efec3-5fdd-8302-8c00-0219d39643d9` | `e2250176268f02cf0758120c5e37077ed7e97394ff6b40dd64203d8d6c4d7434` |
| 3 | schema | THE SCHEMA | `551efe27-1fdb-8303-8c00-02b0f06a45de` | `be5fa653ab676f1fae21aa05f05bf382a8efe94fe90f685de622b4497ceb05c7` |
| 4 | math | THE MATH | `551efe40-dbc5-8304-8c00-0152d88abf05` | `487c4d263df7bd5435149ee525fd05411e75fdb94729a74e5746463f62598f6e` |
| 5 | omarchy | OMARCHY LIVE | `551efed6-1f86-8305-8c00-0292a8cc1c84` | `f04ad3a8ddffd35304882ee9f9cf91c29885b84371e50a8e34f8c3ff463aafaf` |
| 6 | executable | ONE EXECUTABLE | `551efe36-f3db-8306-8c00-03a6341fbc2c` | `c3560c854fa9f239a10eaae75b7c3d74bebe74f13eb121ca499fae766c8c0270` |
| 7 | estate | THE ESTATE | `551efe0f-3ada-8307-8c00-016018671cf9` | `3dfd27daa9cd473986d5254f35bd614471681604c0d1d4e58021faee319b4adf` |
| 8 | proof | THE PROOF | `551efeeb-8b72-8308-8c00-033b9c81a8d1` | `30455c39d566b3668a23ed32abf7c9a764df77a3e9bcc962f77dd681e0c49a66` |
| 9 | room | THE ROOM | `551efe29-a17d-8309-8c00-001b7eccc040` | `8d0c9df68221a50d8b9729b8ab2f5adc0ade69081b8076b365e919eec8620109` |
| 10 | dna | THE DNA | `551efe93-4615-830a-8c00-0260d90ca893` | `64707cb54f84a6ef81a79545593d0b0e5e821278fed2878636e3db4ad2226ae5` |
| 11 | door | THE DOOR | `551efeb0-1cf2-830b-8c00-0085b36d8c67` | `c3484577c7cf177f95635216091d28f839a85cca7fee174b7fd377bd5ee9981b` |

The pattern is visible in the identifiers themselves, which is the
point: every child opens `551efe` (type 0x551, ns 0xefe), carries
version 8 and variant 0b10 (`-8…-8200-` region reads `830N` in the
fourth group: fractal depth 3, domain 0, generation N), and prov 3 /
sig 0 in the `8c00` group. A reader can sort the children by
generation from the raw strings before decoding anything.

## 6. The recursive rule

The encoding is the same at every scale, and the rule is one sentence:
**a record's identifier commits its class, its placement, and a hash
of a content object that names its parent and hashes its content — so
any node can be verified against its parent and its content without
asking any registry, and the walk continues downward as far as records
exist.**

- The estate root names sites (registry records, parent in the record).
- A site names pages (this build: the page mint above).
- A page names sections (the registry in §5).
- A section names the records it presents — the estate section of this
  very page presents 54 public projects, each of which is a record in
  the census (SOM-DOC-10959) under the same discipline.

Decode is K0: local, free, total — any well-formed UUID decodes,
registered or not. Resolution (UUID → the record it names) is a
separate, fallible step owned by each lane's store. The registry
issues, never resolves; the address is not a credential.

## 7. What decode can and cannot establish — graded

**Decode + this registry CAN establish, locally, with no network:**
- the class (type), world (namespace), placement (depth, generation),
  provenance path, and version of any identifier in the tree;
- that a section child's tail is exactly the commitment of a content
  object naming the page UUID as parent (parentage as arithmetic);
- that a section's text hashes to the value its record commits to
  (content integrity against the printed registry);
- that the page file hashes to the value the page record commits to.

**It CANNOT establish, and this document does not claim:**
- **Authorship or authority.** prov 0x3 records which authority path
  the minter asserted. Decode proves the field is there; it does not
  prove the minter was entitled to it. These mints are PROVISIONAL and
  carry no production authority.
- **That the page you fetched is the page that was minted.** The hash
  binds the registry to a specific byte sequence. If the served page
  differs, verification fails loudly — but a served page that was never
  checked proves nothing. Verification is an act, not an ambience.
- **Truth of the sections' contents.** A hash proves the text is the
  text that was committed. Whether the text is *true* is the census's
  and the briefs' burden, graded there.
- **Uniqueness beyond the commitment.** A 42-bit tail is a commitment,
  not a uniqueness proof; the estate's collision evidence lives in the
  T5 measurement (201,152 mints, 0 collisions), not in this tree.
- **Ratification.** Type 0x551 and ns 0xefe are the codes in use,
  dereferenced from live records. The codetable itself is unratified
  until the founder's K1 sitting; every code here is PROVISIONAL.

## 8. Reproduce it

```
python3 ~/workspace/somaco_protocol/docs/page-uuid-mint.py
```

Stdlib plus `~/workspace/substrate/substrate.py`. The script re-derives
every value in §5 from the page file and asserts decode and tail
equality for all twelve records; exit 0 means the printed registry and
a fresh derivation agree. Point it at a different page build and the
hashes (and therefore the tails) change — that sensitivity is the
mechanism working, and it is why this registry names the exact build
it commits to.

## Sources

- `~/workspace/substrate/substrate.py` — codec, PROV table, tail
  derivations, canon discipline (R1 SS0 layout).
- `~/workspace/sites/estate-map/imbuuid/registry.json` — root and site
  records, the page-under-site shape, ns 0xefe as observed.
- `~/workspace/sites/build/index.html` — the page as built 2026-11-29;
  section blocks and titles extracted from this file in the mint run.
- `~/workspace/estate-presentation/protocol-core.md` — field layout and
  the public framing this document stays inside.
- `~/workspace/somaco_protocol/START-LOG.md` — laws in force; all mints
  PROVISIONAL; publication is the founder's tap.
