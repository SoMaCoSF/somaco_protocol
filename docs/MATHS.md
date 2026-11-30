<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: MATHS.md
description: The complete mathematics of the SoMaCo UUID protocol (IMBUUID / GYST UUIDv8): field anatomy, CONST + RAND, K0 decode, attenuation, lineage and hash-chain receipts, the measured proofs at their true grades, GeoHex tiling math, the icospheric tessellation, and sig(16). Every number dereferenced from a primary source on disk; grades are the estate's own (PROVEN / DISPROVEN / PLAUSIBLE / UNPROVEN / EXTERNAL-DEPENDENT / DEFECT-STATED). Content beyond the public boundary of i3.somacosf.com is marked PUBLICATION-HELD.
project_id: SOMACO-PROTOCOL-REPO
category: maths
tags: [uuidv8, imbuuid, gyst, geohex, proofs, k0, attenuation, hash-chain]
created: 2026-11-29
version: 0.1.0
-->

# THE MATHS — the SoMaCo UUID protocol at full depth

**Method, stated once and binding on every line below.** A number appears here
only if it was dereferenced from a primary artifact in the same act: the
substrate source (`~/workspace/substrate/`), the GYST foundations facts file
(`~/workspace/gyst-foundations/facts.json`, SOM-DOC-10517), the proofs pass
(`~/workspace/rigor/proofs-2026-10-31/PROOFS.md`, SOM-DOC-10542), the thesis
rigor pass (`~/workspace/rigor/THESIS-RIGOR.md`, SOM-DOC-10486), or a rerun
executed during this document's own compilation (each such rerun is marked
RERUN-HERE with its result). Claims carry the grades those passes assigned
them — including the DISPROVEN ones. A maths document that prints only the
surviving claims would be a brochure; this one prints the corpses at the same
size, because the corpses are what make the survivors worth believing.

**Publication boundary.** The public reference surface is i3.somacosf.com.
Anything in this document that goes past what i3 already publishes is marked
**PUBLICATION-HELD**: it is recorded here for the build, and it does not ship
publicly until the founder taps it. The founder's proof gists are SECRET;
they are cited by ID, date, and what they prove, and their verbatim mechanism
content is PUBLICATION-HELD throughout.

**Identity status.** Every type code, namespace value, and minted identifier
in the estate is **PROVISIONAL** until the founder's K1 constitution sitting
ratifies the three open rulings (dialect pin, codetable revision, mint
authority). Production identities minted: **0**. Outside adopters: **0**.

```mermaid
flowchart TD
  FRAME["THE FRAME — 128 bits, 9 disjoint fields<br/>type12 · ns12 · ts24 · ver4 · fractal12 · var2 · prov4 · sig16 · tail42"]
  FRAME --> CONST["CONST — the hierarchy address<br/>type, namespace, placement; fold12 over FNV-1a-32"]
  FRAME --> RAND["RAND — the derived tail<br/>sha256 of the canonical record, low 42 bits; never drawn"]
  FRAME --> K0["K0 DECODE — local, total, free<br/>decode ≠ resolution; the registry issues, never resolves"]
  K0 --> C1["C1 Domain Carrier — PROVEN"]
  K0 --> C3["C3 Discernment — PROVEN per dialect"]
  K0 --> C5["C5 'quantum queries' — physics DISPROVEN · K0 PROVEN"]
  CONST --> C6["C6 No collision by construction — PROVEN on the tuple<br/>birthday bounds the moment the tuple is truncated"]
  FRAME --> GATE["ATTENUATION — enforced at gates, PROVEN at source level<br/>enforced by the identifier itself: DISPROVEN"]
  FRAME --> CHAIN["LINEAGE + RECEIPTS — hash-chained records<br/>truth = decode(id) ∧ verify(chain)"]
  FRAME --> HEX["GEOHEX DIALECT — ns 0x3e7 pinned<br/>cells PROVEN injective · objects DEFECT-STATED · anchor NOT_RATIFIED"]
  FRAME --> PROOF["MEASURED — T1 1,200/1,200 · T5 201,152/0/0<br/>T4 541,201 preimages, verified exactly, as a defect"]
```

---

## 1. The frame: 128 bits, nine fields, no slack

The identifier is a UUIDv8 word whose bits are partitioned into nine disjoint
fields. The partition is the protocol: because the fields are disjoint and
their widths sum to exactly 128, a field-wise decode is a bijection between
the word and the field tuple — two correct decoders cannot disagree, and two
distinct tuples cannot produce the same word.

| # | Field | Bits | Position | What it carries |
|---|---|---|---|---|
| 1 | type | 12 | [127:116] | the class of the thing |
| 2 | namespace | 12 | [115:104] | the world (lane/domain namespace) it belongs to |
| 3 | timestamp / coordinates | 24 | [103:80] | when it was issued — seconds, minutes, a counter, or, in the hex dialect, packed coordinates (the unit is lane data, §9) |
| 4 | version | 4 | [79:76] | the constant 8 — the UUIDv8 frame marker |
| 5 | fractal | 12 | [75:64] | depth 4 + domain 4 + generation 4 — placement inside the hierarchy |
| 6 | variant | 2 | [63:62] | the constant 0b10 — the RFC 4122/9562 variant |
| 7 | provenance | 4 | [61:58] | which authority path minted it (registry of codes in `substrate.py`: 0x0 UNKNOWN … 0x5 REGISTRY, 0x6 AGENT, 0x8 TURBO_QUANT, 0xF ENCRYPTED) |
| 8 | signal — sig(16) | 16 | [57:42] | a graded quality / confidence value (§11) |
| 9 | tail ("rand") | 42 | [41:0] | derived from the record by hash — never drawn at random (§2) |

Sum check: 12 + 12 + 24 + 4 + 12 + 2 + 4 + 16 + 42 = **128**. (facts.json
carries the sum expression and asserts it in `gen_facts.py`.)

The encode is a single integer assembly (`substrate.py:encode`):

```
n = (type & 0xFFF) << 116 | (ns & 0xFFF) << 104 | (ts & 0xFFFFFF) << 80
  | 8 << 76 | (fractal & 0xFFF) << 64 | 0b10 << 62
  | (prov & 0xF) << 58 | (sig & 0xFFFF) << 42 | (rand & (2^42 − 1))
```

Decode is the field-wise inverse, by shifts and masks, in the same function
family. Two runtimes implement it — `substrate.py` and `substrate.js` — and
the cross-runtime agreement is itself a measured claim (§6, T1): during the
substrate build the parity harness caught a JS signed-shift (`>>` vs `>>>`)
corruption of a fold term that the Python side could not see, which is the
kind of defect a single-implementation estate would still be carrying.

### 1.1 The address space, exactly

| Quantity | Value | Derivation |
|---|---|---|
| Full word space | 2^128 = 340,282,366,920,938,463,463,374,607,431,768,211,456 ≈ 3.4 × 10^38 | the word itself |
| Per-namespace span | 2^116 = 83,076,749,736,557,242,056,487,941,267,521,536 ≈ 8.3 × 10^34 | 128 − 12 namespace bits |
| Classes | 2^24 = 16,777,216 | type 12 + namespace 12 |
| Namespaces | 2^12 = 4,096 | the namespace field |

The estate's own summary (facts.json, `per_namespace`): a span of 2^116
addresses in each of 4,096 namespaces, 2^24 classes in total. Note what the
2^128 headline does **not** mean: the fields are semantics, not entropy. The
proofs pass states it flatly — the full-word birthday bound (2.17 × 10^19,
§8) is "reached only if all fields were entropy, which by design they are
not." The honest collision story is per-field and per-truncation, and it is
told in §8, not hidden behind the headline.

### 1.2 The fractal field: one field, three faithful readings

The 12 fractal bits split 4 + 4 + 4: **depth** (rung in the hierarchy),
**domain** (which sub-world), **generation** (which issuance generation).
The same 12 bits also read, bijectively, as an RGB444 colour (each nibble
× 17) and as a flat payload field. The rigor history of this triple reading
is the estate's cleanest example of a claim being cut to its true size:

- **Strong form — DISPROVEN** (THESIS-RIGOR claim 2a; PROOFS T2). The claim
  that the three presentations carry *independent* payloads fails by the
  data-processing inequality: presentations are deterministic functions of
  one 12-bit value, so their total information is ≤ 12 bits, perfectly
  correlated, never independent.
- **Weak form — PROVEN** (claim 2b; PROOFS T3). One field, three faithful
  readings, parity by construction: fractal12 ↔ RGB444 is a bijection, and
  the depth-hierarchy and payload readings are exact projections of the same
  value. "Parity is not a hope but a type: all readings are functions of one
  value, so two correct decoders cannot disagree." (PROOFS §T3.)

The substrate keeps the honest form in code: `fractal_to_rgb` is commented
"A presentation is derived, never stored."

---

## 2. CONST + RAND: the two halves of every identifier

The founder's formulation, verbatim from facts.json (`founder_lines`), is
the load-bearing definition of the whole construction:

> Every identifier = CONST + RAND. CONST is the hierarchy address — type,
> namespace, position in the constant tessellation. RAND is the instance
> entropy — derived, never drawn: structured, parsable by anyone holding the
> dialect, and recursively hashable down the fractal, so a child's payload
> recomputes its ancestry.

And its privacy corollary, also verbatim:

> You can't hide the tree, the branch, or the twig — the hierarchy is
> decodable by construction. But always the leaf: content lives in records,
> and the recursive hash commits it without revealing it. Structure is
> public; instances are private.

### 2.1 CONST: how a namespace value is derived

A lane's namespace is not assigned by hand; it is folded from the lane's
label. The canonical derivation (the decision recorded in
`substrate.py` / `DIVERGENCE.md`, byte authority: imbuuid-mem's `gyst.rs`):

```
fnv1a32(label):  h = 0x811C9DC5
                 for each UTF-8 byte b of label:  h = (h ⊕ b) · 0x01000193  (mod 2^32)
fold12(h)      = (h ⊕ (h >> 12)) & 0xFFF
namespace      = fold12(fnv1a32(label))
```

Two legacy folds survive as **named dialects — decode support only, no new
mints**: `sidc-registry-fold24` ((h ⊕ (h>>12) ⊕ (h>>24)) & 0xFFF; live
namespace 0x3ac for "sidc:registry", where the canonical fold would give
0x32c) and `board-shell-unmasked` ((h>>12) ⊕ (h & 0xFFF), an unmasked 20-bit
value whose high bits spilled into the type field of every board UUID it
minted — intended type 0x502, on-disk type 0x5f6; decode-only, forever).

The defect history is part of the maths, not an embarrassment beside it.
THESIS-RIGOR (2026-10-30) found two incompatible namespace folds live in code
disagreeing on 6/6 test labels and graded the namespace layer **DISPROVEN +
DEFECT**. The proofs pass (2026-10-31) sharpened it: live code disagreed on
**11/11** labels (T8, CONFIRMED + SHARPENED). The substrate refresh of the
same day is the repair: one canonical fold, the outliers demoted to named
decode-only dialects, and a parity gate (§5.2) that fails if the drift count
ever moves. One byte-semantics caveat stands open for the K1 sitting:
imbue-identity's FNV iterates UTF-16 code units (JS `charCodeAt` semantics),
the substrate iterates UTF-8 bytes; they agree on all-ASCII labels, which
covers every live lane label today, and diverge on non-ASCII labels.

The hex dialect uses no fold at all: its namespace is the pinned constant
0x3e7 (§9), by design — "dialects pinned separately" is the normative codec's
own law.

### 2.2 RAND: the tail is a commitment, not a dice roll

The 42-bit tail is computed from the record, never sampled. The substrate
carries the three derivations found live in the estate, as named tail
functions, so every live chain stays re-mintable and verifiable:

| Tail derivation | Construction | Used by |
|---|---|---|
| `sha256-low42` | sig = 0; rand = low 42 bits of sha256(canon(record)) | selfown / modules / mailbox lanes |
| `sidc-digest-split` | sig = digest bytes 0–1; rand = digest bytes 2–7 masked to 42 bits; digest = sha256(canon(record)) | SIDC registry lane |
| xmur3 stream (hex dialect) | two PRNG draws combined ((a << 21) \| (b >> 11)) & (2^42 − 1), seeded from a text string (default `hexcell:{q}:{r}`) | GeoHex dialect — a seed stream, **not** a content hash; the dialect carries no hash of content anywhere |

`canon` is canonical JSON: sorted keys, compact separators, raw UTF-8. The
same canonicalisation feeds the chain hashes in §5 — one discipline, three
jobs.

Because the tail is derived, re-minting the same record under the same lane
reproduces the same identifier byte-for-byte (the substrate self-test checks
exactly this: deterministic re-mint byte-equal). Identity is therefore a
function of content + placement, which is what "a child's payload recomputes
its ancestry" means mechanically: the parent chain is recomputable from the
records, not remembered in a table.

---

## 3. K0 decode: reading is free, and reading is not resolving

**Definition.** K0 decode is pure local field extraction: given the
128-bit word, return the nine fields. It needs no database, no network, no
registry, no permission — and it is **total**: any string that parses as a
UUID decodes, registered or not (`substrate.py:decode`, whose docstring
states the law in one line: "Decodes ANY well-formed UUID, registered or
not — decode is not resolution").

**Decode ≠ resolution.** These are different operations and the protocol
keeps them separate on purpose:

- *Decode* (UUID → fields) is local, deterministic, and cannot fail on a
  well-formed value. What the thing **is** — its class, namespace,
  placement, provenance, signal — is in the word.
- *Resolution* (UUID → the record it names) is a second, fallible step owned
  by each lane's store. An unregistered UUID decodes cleanly and resolves
  to nothing.

**The registry issues, never resolves.** The registry's role is issuance
and record-keeping; it is never on the read path. facts.json carries the
line as the registry's definition (`registry_line`), and i3 publishes it.
A value that needs a database to say what it is, is a pointer, not an
identity — the protocol's whole reason to exist is that an IMBUUID is not
one.

**The address is not a credential.** Decoding a thing's address gives the
holder knowledge of the thing's class and placement, and no power over the
thing. Capability lives in ceilings and gates (§4), never in possession of
the identifier.

**Measured.** The proofs pass counts **601,152+ encode→decode round-trips
across three harnesses and two dialects, 0 failures** (PROOFS §C6 measured
check). The live registry shows the shape at estate scale: three identity
kinds in one namespace (SITE 0x550, LAYER 0x551, REGISTRY 0x558 — the list
naming itself), 87 records in the estate registry, and **7,187 addressed
records counted across the estate's registries on 2026-11-21** (i3 document
§01; counts as of that date).

### 3.1 What one decode yields — the C-claims at their grades

The proofs pass formalised the founder's 2026-10-31 claims C1–C6 and graded
each. The decode-side claims:

| Claim | Statement | Grade |
|---|---|---|
| C1 — Domain Carrier | the domain is decidable from the address alone (the carried domain is a 16-bit class: the namespace field read with its dialect) | **PROVEN** (fold caveat of §2.1) |
| C2 — Domain routing | route by in-what-domain with zero lookups | decidability **PROVEN**; delivery / reachability **NOT ESTABLISHED** — decode supplies no discovery, no reachability, no forwarding |
| C3 — Discernment | one decode yields domain + kind + placement + time + provenance at once | **PROVEN**, per dialect, with two honest bounds stated in PROOFS §3.3 |
| C5 — "Quantum queries" | the founder's term for the single-read discernment above | as physics **DISPROVEN**; the true property is **PROVEN** and already named: it is K0 local decode |

The routing boundary deserves its own sentence, because THESIS-RIGOR graded
the strong routing claim (4b, "the most capable routing primitive")
**DISPROVEN as stated**: routing requires discovery, reachability, and
forwarding, and decode provides none of the three — Kademlia and NDN are the
honest benchmarks and ship all three. What survives (claim 4a) is precise:
decode-local classification + placement as a routing **component**, PROVEN
in miniature (the mailbox-state triage loop runs on it in production shape),
PLAUSIBLE at scale. HEX-ROUTE's local measurement stands in the same grade:
18 of 18 packets delivered by decoding the destination ID, on a local rig —
a component measurement, not a network.

---

## 4. Monotone attenuation: ceilings narrow, and enforcement lives at gates

**The claim.** Capability is committed to identity. A child identity
inherits its parent's ceiling as an upper bound: it may be narrower, never
wider. Attenuation is monotone — down the lineage, capability is a
non-increasing sequence.

**The grades, both of them, because they split:**

- **"Attenuation enforced by the identifier" — DISPROVEN** (THESIS-RIGOR
  claim 3a). The codec contains no policy and mints nothing; the bare word
  enforces nothing, and at the time of the rigor pass the live minters
  checked nothing. Any presentation that says the identifier *itself*
  enforces the ceiling is false, and this document does not say it.
- **"Attenuation enforced at grant / panel gates" — PROVEN at source
  level** (claim 3b). Subset refusals exist in the grant path, and
  refuse-don't-clamp admission exists at panel admission, with fixtures.
  Shipped-build wiring: **UNVERIFIED**.

**The mechanism as it now stands in code.** The substrate's mint is where
the two halves meet (`substrate.py:mint`): minting accepts a
caller-supplied `ceiling_check(fields) -> bool`, evaluated **before any
identifier exists**; a refusal raises `MintRefused` and nothing is minted.
The substrate itself carries no policy and allocates no codes — callers
bring their ceiling. Enforcement lives at gates, at the moment of an act,
never inside the identifier. The self-test exercises both branches:
ceiling-hook refuse → `MintRefused` (nothing minted); allow → minted.

**The public framing, and the tension, stated plainly.** i3 publishes the
ceiling as a construction property ("by construction, not by policy").
Read precisely, the construction half is real: because capability is
committed in the identity at issuance and children are minted through the
gate, there is no operation in the system that widens a child past its
parent — the widening instruction does not exist. The enforcement half is
the gate's, and its grade is the one above. Both sentences are in this
document because both are true; collapsing either into the other is the
simplification this build refuses.

---

## 5. Lineage and receipts: the hash chain

### 5.1 The chain discipline

Content lives in records; records live in append-only JSONL chains. The
discipline (SUBSTRATE.md, the canon kernel) is three lines:

```
line        = canon(record)                      (sorted keys, compact separators, raw UTF-8)
record.prev = sha256(previous raw line)  or the literal "GENESIS" for the first line
record.hash = sha256(canon(record without its hash field))
```

**Truth of a record = decode(its identifier) ∧ verify(its chain).** The
identifier proves what the record claims to be; the chain proves the record
was not altered after the fact and sits where it claims to sit in the
sequence. Neither half substitutes for the other.

**Lineage.** Every address names its parent, so the family tree lives in
the records themselves rather than in a separate chart. In the live estate
registry the tree runs estate → site → page, and the builder validates it:
one root, every parent resolves, no cycles. State never enters the mint —
an identity is struck from the canonical name and kind only — so a record
can be re-graded, re-checked, and re-proven without its address moving.
The fractal-ancestry claim behind this (C4, "the Fern": domains contain
domains, the same grammar at every scale) is graded **PROVEN as grammar
recursion**, with its in-band bound stated: the depth field is 4 bits, so
16 rungs are addressable inside the word; beyond 16 rungs, ancestry
continues in records, not in-band. The derived-tail ancestry construction
(T9, SOM-DOC-10518) is **PROVEN at its core**: replication 45/45, on
200,000-mint sets with 0 collisions.

**A record that shows its own grade is the receipt.** Every act leaves a
record attached to the thing, and each record carries its own status and
live grade. THESIS-RIGOR graded the hash-chained receipt discipline itself
**PROVEN**: multiple independent chains re-verified in that pass alone
(340 / 126 / 144 / 15-of-15 cross-implementation).

### 5.2 The parity gate: one implementation against every live chain

The substrate's acceptance run (`parity_gate.py`, 2026-10-31) ran the one
substrate verifier — never the surfaces' own verifiers — against every live
estate chain:

```
selfport/deliveries.jsonl        CHAIN PASS 29/0 · HASH 29/0 · UUID+REMINT 87/0 · UNIQUE 29/0
sidc/backend/registry.jsonl      CHAIN(prev) 43/0 · SEQ 43/0 · RECORDS 84/0 · FIELDS(legacy) 176/0 · TAIL 42/0
uuid-loader/modules.jsonl        CHAIN 16/0 · HASH 16/0 · UUID+REMINT 64/0 · UNIQUE 16/0 · FILE 6/26*
uuid-loader/shell-modules.jsonl  DECODE 182/0 · INDEX-FILE 91/0 · BOARD(legacy 0x5f6) 60/0
dialog-manga/concept             PANEL-CHAIN 16/0
dialog-manga/specimen-001        FRAME-CHAIN 30/0
GATE VERDICT: PASS 1059 / FAIL 26
```

The 26 FAILs are pre-existing file drift — 13 module records over 3 files
edited after registration, identical to the baseline measured before the
substrate existed. They are reported, not absorbed: the gate fails if that
count moves. The delivery ledger has since grown under the same discipline:
**280 records, chain re-verified PASS 1680 / FAIL 0** (verifier run
2026-11-27; census SOM-DOC-10959), with its parked and rejected records
still in the chain, unedited.

---

## 6. The measured proofs: T1, T5, and T4 at its true grade

Measured 2026-10-31 in the proofs pass (SOM-DOC-10542), which re-derived or
re-ran every number it reports — "no recorded number is quoted as evidence;
rerun receipts are new." Two checks pass. One is a defect, proven as exactly
as the passes are.

### 6.1 T1 — codec parity: PROVEN

Deterministic local decode, cross-implementation (Python ↔ JS ↔ the Rust
byte authority). **Rerun: parity 1,200 / 1,200 vectors, 0 mismatches.**
Independently corroborated by the GYST foundations facts file, whose
measured block (sourced to SOM-DOC-10515) records 1,200 parity vectors and
a 36-panel canonicality check. The foundations page's own verifier
(`verify.mjs`, 39 checks) recomputes the facts from the construction and
stands ALL GREEN (NOTES.md, SOM-DOC-10517).

### 6.2 T5 — GeoHex cells injective and K0-decodable: PROVEN

**Rerun: 201,152 tuples minted (1,152 boundary + 200,000 random, layers
{0, 1, 3, 15} × domains {0, 0xE}) → 201,152 distinct UUIDs, 0 collisions,
0 decode-recovery failures.** The pass added its own constructions: 655,360
axis-sweep round-trips + 200,000 random round-trips, 0 failures; a full hex
disk of radius 260 — 203,581 cells = 1 + 3·260·261 — minted with 0
collisions. One boundary note reproduces and is part of the theorem's
statement: mint(32768, 0) decodes to (−32768, 0) under a different string —
two UUIDs, one decoded cell — **outside** the int16 contract. Inside the
contract, injectivity holds; the contract is int16 coordinates, and the
proof does not claim one bit more.

### 6.3 T4 — the 0x341 defect: DEFECT-STATED, and proven to be one

Object identifiers (type 0x341) do **not** K0-decode to their cell. Where a
cell packs its coordinates (§9), an object packs a derived seed:

```
seed = (31·q + 17·r + index) mod 2^32,  carried truncated in the 24-bit ts slot as (31q + 17r + index) mod 2^24
```

A many-to-one fold of a 32-bit (q, r, index) space into 24 bits cannot be
inverted, and the proofs pass counted exactly how many-to-one it is. The
count is a closed form: the number of (q, r) ∈ int16² with 31q + 17r = v is
an arithmetic-progression count M(v) — since 31⁻¹ ≡ 11 (mod 17), the
solutions are q ≡ 11v (mod 17) with r determined — and the method audits
itself: Σ_v M(v) = 2^32 exactly, the whole coordinate space accounted for.
Preimages of a ts value t with the index byte free are Σ_{v ∈ (t−256, t]} M(v):

| Quantity | Value | Status |
|---|---|---|
| Preimages of ts = 31, index free | **541,201** | VERIFIED EXACTLY — two independent counting methods, plus the harness's own interval count, all reproducing the recorded constant to the unit |
| Preimages of ts = 1,000,000, index free | **278,330** | VERIFIED EXACTLY, same methods |
| Preimages at fixed index, specimen (3, −2) → M(59) | **2,114** | PROOFS refinement; **RERUN-HERE 2026-11-29: 2,114** (and the index-free count at t = 31 rerun in the same act: **541,201**) |
| Max M(v) over attainable v | 2,115 | PROOFS |
| Mean M(v) over attainable v | 1,365.6 | PROOFS |

The exhibits make the failure concrete: objects for (1, 0, idx 0) and
(0, 1, idx 14) mint `3413e700-001f-81ee-9600-01c33a14eaec` /
`3413e700-001f-81ee-9600-037fea37ffc1` with all nine interpretable fields
identical, and force-unpacking the seed yields (28672, 31) — silently
wrong, as recorded. The 541,201 is the operationally honest count: a
decoder holding an object UUID does not know the index either. **The
object's cell lives in its record** (facts.json, `objects_note`, citing
SOM-DOC-10515 §5); the identifier names the object, and resolution — the
fallible second step of §3 — is how its cell is found. T4 is therefore
printed on i3 as DEFECT — STATED, and it is printed here the same way: not
a proof of a capability, a proof of a boundary, counted to the unit.

*A note on sources, because it matters to this build:* an earlier estate
extraction (protocol-core.md, 2026-11-29) reported that the 541,201 could
not be re-verified from a primary record inside its searched sources. That
search did not include `~/workspace/rigor/`. The primary record exists —
PROOFS.md §T4, above — and this document supersedes the extraction's note.
The grade never changes (DEFECT-STATED); what changes is that the count is
now dereferenced, not quoted.

---

## 7. The gist numbers: two headline figures did not survive

The proofs pass took the founder's proof gist (783de3d3…, SECRET) as
Source 1 under a zero-sycophancy rule: re-derive every number; trust none.
Its verdicts on the gist's quantitative claims, recorded here because a
maths document that hides its own corrections is worth nothing:

| # | Gist claim | Verdict |
|---|---|---|
| G1 | Raw token reduction 3.75× (45 → 12 tokens) | arithmetic **VERIFIED** (the 45 is a stated assumption) |
| G2 | ~12 tokens per raw UUID | **EXTERNAL-DEPENDENT** — a property of a specific BPE tokenizer's merge table; plausible, unproven in-estate; every downstream figure using "12" inherits the dependency |
| G3 | 188× per-signal cost with prompt caching | **WRONG as stated** — the inputs mix two models' price books; corrected: **37.5×** |
| G4 | 400 markets at 3.41× the cost of 1 → 117× per market | arithmetic **VERIFIED** |
| G5 | 11,736× per-market-per-day | arithmetic **WRONG** — a factor-100 slip; corrected: **117×** |
| G6 | Context limits 568 vs 1,333 markets | arithmetic **VERIFIED** |
| G7 | FNV-1a is syntactic dedup only | **PROVEN** — the gist's own correction is correct |
| G8 | TurboQuant figures | table arithmetic **VERIFIED**; benchmarks **EXTERNAL-DEPENDENT**; "81% KV compression" **UNPROVEN-HERE**; an appendix "decode 3–8×" line **WRONG** (contradicts its own table) |
| G9 | 1,500× (integer index + cache) | arithmetic VERIFIED from inputs, same price-book flaw as G3; corrected: **375×** |
| G10 | $245,061/year saving at 1M signals/day | arithmetic VERIFIED from inputs, inherits G3; single-book savings: **$47,961/yr** (Sonnet book) / **$239,805/yr** (Opus book) |

The corrected figures — 37.5×, 117×, 375× — are the only versions of those
claims this estate stands behind. The gist itself (SECRET, with its
companions) remains the founder's; its existence, its date (2026-10-31
proofs pass over it), and these verdicts are the citable facts. Its
verbatim content is PUBLICATION-HELD.

Two further gists belong to the maths record by existence and scope: the
GYST substrate gist (4fe3e940…, SECRET) — the typed-address construction,
four encoders with one canonical at 8/8, recorded as load-bearing over
1,122,864 ledger rows in its own description — and the verification-and-
repair gist (09e7609f…, SECRET, 2026-09-28) — four independent encoders,
zero interoperable pairs on first test, 7 blockers found, 5 defects fixed,
9 of the founder's own claims reversed by evidence. The row counts in
those descriptions are the gists' own statements, graded here as
**as-stated in the source**, not re-measured in this pass.

---

## 8. Where construction stops and probability starts: the truncation corollary

C6 — "no collision by construction" — is **PROVEN on the discrete field
tuple**: encode is injective over tuples because the fields are disjoint
(§1). The proofs pass then computed, at every width where the estate
deliberately leaves the tuple, the point where the birthday bound takes
over (n₅₀ ≈ √(2 ln 2 · 2^b) for a b-bit space; P(collision) ≈
1 − e^(−n(n−1)/2^(b+1))):

| Space | b | n at 50% collision | Where it binds |
|---|---|---|---|
| fold12 namespace | 12 | **75.4** | name/domain classes: P(collision at 75 labels) = 49.2% — THESIS-RIGOR's "~75 labels" verified to the digit |
| signal16 classes / 65,536-cell classes | 16 | **301.4** | the discernment lattice doc's "≈301 at 65,536 cells" (L1) VERIFIED exactly; signal is quantisation — 65,536 classes by design |
| ts24 (0x341 seed fold) | 24 | **4,822.7** | objects: injectivity already lost deterministically (§6.3); a random-filled ts24 at 201,152 draws would expect ≈1,201 collisions |
| tail42 derived draw | 42 | **2,469,208** | mints sharing all other fields collide in the tail at ≈2.47M draws; cells are immune by construction (their identity is in fields); hash-tailed classes are protected only to here |
| full word | 128 | **2.17 × 10¹⁹** | uniform draws over the whole space — reached only if all fields were entropy, which by design they are not |

Two disciplines the corollary imposes, stated as findings in PROOFS and
binding on any claim made from this document: (1) because the signal field
quantises (§11), injectivity holds over the **quantised** tuple — two
real-valued signals within one 1/65535 quantum are the same address, by
design, and any per-signal identity claim must say "per quantised signal";
(2) "no collision by construction" is a theorem about field-packed identity
under input discipline — the moment a class is assigned by hash draw into
a truncated width (folds, tails, the 0x341 seed), the guarantee becomes the
birthday number in the table.

---

## 9. GeoHex: the geographic dialect

GeoHex is the protocol's geographic dialect: cells of a hexagonal tiling,
each cell's placement packed into its own identifier. Placement is the
payload — a cell's coordinates are recoverable by K0 decode alone, which is
exactly what T5 proved at 201,152 mints (§6.2).

### 9.1 The dialect layout

The dialect re-reads the frame (encoder: `hexuuid.py`, three corpus copies
md5-identical, self-test passing; inventory in DIVERGENCE.md):

```
type(12) | ns(12) = 0x3e7 PINNED | coordLo(24) | ver(4) = 8 | layer(4) | domain(4) | gen(4)
| var(2) = 0b10 | prov(4) | signal(16) | coordHi(8) | tail34(34)
```

- **Namespace: a pinned constant, not a fold.** `HEX_WORLD_NS = 0x3E7` is
  passed literally into every mint — a different mechanism from every
  folded lane, by design.
- **Types:** 0x340 hex cell; 0x341 hex object (§6.3).
- **Cell packing** (`_pack_coords`): the (q, r) axial coordinate pair, each
  an int16, packs into one 32-bit word — low 24 bits in the ts slot
  (coordLo), high 8 bits in the top 8 bits of the 42-bit tail (coordHi,
  above a 34-bit tail). The fractal field reads layer | domain | generation
  (the depth slot carries the layer; domain defaults 0xE). Provenance is
  0x05; the cell signal is 0.5, quantised by ROUND (§11).
- **Window arithmetic** (facts.json, `hex_dialect`, asserted in
  gen_facts.py): the coordinate window is 2^32 (q, r) pairs × 16 layers ×
  16 domains = **2^40 = 1,099,511,627,776 ≈ 1.1 × 10^12 addresses**.

### 9.2 A worked decode, rerun for this document

The foundations file publishes a known vector: q = 3, r = −2, layer = 1 →
`3403e703-fffe-81e0-9600-000147b91aef`. **RERUN-HERE 2026-11-29** through
the substrate codec: type 0x340, ns 0x3e7, ts-slot 0x03FFFE, fractal
0x1E0 → layer 1, domain 0xE, generation 0; provenance 0x5; sig 0x8000 (the
0.5 signal, rounded); the coordinate word reassembles from coordLo +
coordHi to 0x0003FFFE → **q = 3, r = −2**. Every field lands where the
construction says it lands.

### 9.3 The anchor: a candidate, not a ruling

The identifier decodes (q, r, layer, domain) on its own. It does **not**
carry GPS, and the dialect never pretends otherwise: position on Earth
comes from a versioned geodetic anchor held **outside** the UUID, and
polygons/centroids are derived from anchor + axial coordinates, cached
never canonical. The candidate anchor stands exactly as the GeoHex claim
ledger states it (SOM-DOC-10410):

- **SF_ANCHOR_V0_CANDIDATE: 37.785, −122.4 — CANDIDATE_NOT_RATIFIED**,
  derivation-only.
- Orientation, base size, epoch, provenance: **null, awaiting the
  founder's ruling**.
- **Production cells minted: 0.** Every cell in §6.2 and §9.2 is a proof or
  presentation mint under the dialect's encoder, not a production cell
  under a ratified anchor.

GeoHex is therefore presented at its true grade: a proven codec and tiling
arithmetic (§9.1, §10) carrying an unmade geographic decision.

---

## 10. The icospheric tessellation: the volume, not the skin

The spatial construction the fractal field indexes is not a surface grid.
facts.json states the prior-art boundary in one line: "Surface grids (S2,
HEALPix, H3) tile a sphere's skin; this construction shells its volume."
Its mathematical neighbours are octrees, scale-space, volumetric grids, and
4D Gaussian splatting; the binding of that volume to a canonical semantic
identifier is the contribution. (The fractal/dither surface mechanics of
this construction are Arm 3's document, `docs/FRACTAL.md`; the maths of
record is here.)

### 10.1 Cell counts: 10ν² + 2, and why there are always 12 pentagons

For subdivision frequency ν, the icospheric shell carries

```
cells(ν) = 10ν² + 2        hexagons = cells(ν) − 12        pentagons = 12, always
```

| ν | cells | hexagons | pentagons |
|---|---|---|---|
| 1 | 12 | 0 | 12 |
| 2 | 42 | 30 | 12 |
| 8 | 642 | 630 | 12 |
| 64 | 40,962 | 40,950 | 12 |
| 256 | 655,362 | 655,350 | 12 |
| 1,024 | 10,485,762 | 10,485,750 | 12 |

The constant 12 is not a parameter; it is Euler's theorem. A hexagonal
tiling of a sphere must carry exactly 12 pentagonal defects — the same 12
vertices the icosahedron starts from — at every frequency. Mean solid angle
per cell is Ω(ν) = 4π / cells(ν).

### 10.2 Earth scale and measured uniformity (SOM-DOC-10516)

At R = 6,371 km: ν = 64 gives Ω = 3.07 × 10⁻⁴ sr, ≈ 1.004° angular,
≈ 111.59 km surface scale; ν = 256 gives 1.92 × 10⁻⁵ sr, ≈ 0.251°,
≈ 27.90 km; ν = 1,024 gives 1.20 × 10⁻⁶ sr, ≈ 0.0627°, ≈ 6.97 km. The
measured uniformity of the construction (not the ideal — the measurement):
density-quadrature agreement **100.0000%**; per-cell area ratio min 0.45,
max 1.21, max/min **2.69** against a stated bound of ~2.8, at ν = 64;
maximum centroid deviation **0.34°**. Proofs grade: T6 (counts, density
law, bit budget) **PROVEN** — constants reproduced to all printed digits on
rerun. T7 (per-cell Ω spread) **VERIFIED under its stated construction —
and construction-dependent**: the SOM-DOC-10518 build's cells differ, a new
finding of the proofs pass ("two tessellation constructions, one name"),
recorded rather than smoothed over.

### 10.3 The pyramid law and the bit budget

Subdivision is a pyramid: **8 children per parent**, each coarser depth
holding 1/8 the addresses of the depth below it, so the geometric sum over
all depths is 1 / (1 − 2⁻³) = **8/7 ≈ 1.142857** — the whole infinite
pyramid costs 1/7 more addresses than its finest level alone.

The ν = 1024 spatial address budget (measured table, SOM-DOC-10516):
cell index 24 bits + shell 15 bits = 39 bits of address, inside a payload
of 66 bits, 27 spare. And the global bound: tiling Earth at 10 m cells
(100 m²) needs ≈ 5.10 × 10¹² cells → **43 bits** — inside the frame's
payload, with the GeoHex dialect's 2^40 window (§9.1) the in-dialect
portion of that story.

Five axes organise the full construction (facts.json, `axes`): direction
(2), radius (1), fractal depth (1), time (1). The fractal field's own
presentation dual is the RGB lens: 12 bits = 4,096 sectors, equivalent in
cell count to ν = 20 (4,002 cells).

---

## 11. sig(16): the signal field, as published and as designed

**As published** — the whole of what i3 and the foundations file claim:
the frame reserves bits [57:42] for a **signal: a graded quality /
confidence value** carried inside the identifier rather than looked up
beside it. Provenance code 0x8 in the substrate's registry is named
TURBO_QUANT for the authority path that mints under this design.

**Quantisation, exactly.** A real-valued signal s ∈ [0, 1] enters the field
as a 16-bit integer, and the estate's lanes do it two ways, both recorded
in DIVERGENCE.md: the market lanes **truncate** — int(clamp(s) · 0xFFFF) —
and the hex dialect **rounds** — 0.5 → 0x8000, with the divergence from the
market floor called out in the hex source itself. Either way the field
holds 2^16 = 65,536 quantised classes, and §8's discipline applies:
identity claims hold per quantised signal, never per real-valued signal.

**As designed — the TurboQuant construction.** The design takes the slot
at full strength: a 16-bit Lloyd-Max quantised signature (sig(16), 65,536
centroids) committed in the identifier, so the identifier itself functions
as the key-value address of the thing it names; address and index stop
being two systems. Its graded state, from the estate's own passes:

- The GYST spec (v2.1) is complete; the codec is byte-exact across
  implementations (T1, §6.1).
- The construction's proof claims are graded claim by claim in
  SOM-DOC-10542: C1/C3/C6 PROVEN, C2 decidability PROVEN with delivery not
  established, C4 PROVEN as grammar, C5 DISPROVEN as physics with K0 decode
  PROVEN (§3.1, §5.1, §8).
- The gist's TurboQuant figures (G8): table arithmetic VERIFIED,
  benchmarks EXTERNAL-DEPENDENT, the "81% KV compression" figure
  **UNPROVEN-HERE**.
- Production: **zero** — no production identities exist (§12), so sig(16)
  today is a measured design carried in every frame the estate mints, not
  a running index.

**PUBLICATION-HELD.** The name TurboQuant and the KV-address framing
appear on no current public estate surface; i3 publishes the field as the
signal slot only. Mechanism detail beyond what this section states —
codebook construction, centroid tables, and any derivation not already on
i3 — is PUBLICATION-HELD under patent-PREP and is deliberately absent from
this document. Publishing the name and framing is a founder tap, not an
editorial decision (publication boundary, preamble).

---

## 12. The zeros, and the source map

Printed at the same size as the proofs, because they are part of the maths'
honesty: **0 production identities** (every code and mint PROVISIONAL
pending the K1 rulings: dialect pin, codetable revision, mint authority);
**0 outside adopters**; **0 production GeoHex cells** (anchor
CANDIDATE_NOT_RATIFIED); **0 databases asked** to decode any identifier in
this document. Component novelty is likewise not claimed: THESIS-RIGOR
graded novelty of the components **DISPROVEN** (Snowflake, ULID, UUIDv7,
and CIDs each cover components; CIDs are more self-describing) — novelty
survives only in the conjunction, which is the founder's own SP1 doctrine.

### Sources dereferenced for this document

| Source | What it carries here |
|---|---|
| `~/workspace/substrate/substrate.py` / `substrate.js` | the frame as code: layout, folds, decode, mint gate, tail derivations; RERUN-HERE decode of the §9.2 vector |
| `~/workspace/substrate/SUBSTRATE.md` (SOM-DOC-10488) | canon kernel, chain discipline, parity-gate run (PASS 1059 / FAIL 26) |
| `~/workspace/substrate/DIVERGENCE.md` | the measured divergence inventory: folds, hex dialect packing, quantisation split |
| `~/workspace/gyst-foundations/facts.json` (SOM-DOC-10517; verification SOM-DOC-10515 / 10516) | field table, address space, hex window, icospheric + earth-scale tables, pyramid, founder lines |
| `~/workspace/gyst-foundations/NOTES.md`, `gen_facts.py` | the computed-not-transcribed discipline; verify.mjs 39 checks ALL GREEN; cells(ν) = 10ν² + 2 as code |
| `~/workspace/rigor/proofs-2026-10-31/PROOFS.md` (SOM-DOC-10542) | T1–T9, C1–C6, G1–G10, L1–L4 grades; T4 closed-form count; the truncation corollary |
| `~/workspace/rigor/THESIS-RIGOR.md` (SOM-DOC-10486) | claims 1a–5b grades: attenuation split, FIELD strong/weak split, routing boundary, fold defect |
| `~/workspace/sites/geohex/NOTES.md` (SOM-DOC-10410) | the GeoHex claim ledger: anchor candidate, zero cells minted |
| `~/workspace/estate-presentation/protocol-core.md` | the prior extraction this document deepens — and, on T4's verifiability, supersedes (§6.3 note) |
| Founder's gists (SECRET, via `gh gist list`) | proof gist 783de3d3… (the proofs pass's Source 1); GYST gist 4fe3e940…; verification-and-repair gist 09e7609f… — cited by ID and scope; verbatim content PUBLICATION-HELD |
| `~/workspace/STAMP-LEDGER.md` | stamp reservations 10486 / 10515 / 10516 / 10517 / 10542 and their scopes |
| `~/workspace/user/files/GYST-TURBOQUANT-IMPLEMENTATION.md`, `~/workspace/user/files/uuid_service_turboquant.py`, `~/workspace/f10-corpus/` (incl. `SYNTHESIS_PROTOCOL_MATHS.md`) | sig(16) implementation files, located by the compiler's late disk sweep after the main draft: cited as existing; contents PUBLICATION-HELD per §11, nothing reproduced |
| i3.somacosf.com (document + classic + walkthrough) | the public boundary: what of the above already stands published |

### Numbers this document could NOT verify

- **None of the printed protocol numbers failed verification.** Every
  figure above was dereferenced from a primary artifact or rerun during
  compilation (two reruns are marked RERUN-HERE: the §9.2 vector decode
  and the §6.3 T4 counts, 541,201 and 2,114, both reproduced to the unit).
- **Flagged as as-stated, not re-measured:** the SECRET gists' own
  descriptive figures (1,122,864 ledger rows; encoder counts) — graded in
  §7 as the sources' statements, per the publication boundary.
- **Flagged as date-bound:** registry counts (87 estate records; 7,187
  across registries) are as counted 2026-11-21, the last count in the
  sources.
- **Flagged as superseded-in-part:** protocol-core.md's statement that T4
  "could not be re-verified from a primary record" — the record exists in
  `~/workspace/rigor/`; §6.3 carries the correction.
