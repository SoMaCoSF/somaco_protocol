<!--
Ghost Catalog Header
file_id: SOM-DOC-UNASSIGNED-v0.1.0
name: AGENT-PROMPT.md
description: The standalone "GIVE THIS PROMPT TO YOUR AGENT" text. Everything between the two horizontal rules below is the prompt itself, self-contained: a stranger pastes it to their own agent and that agent can decode the page UUID, walk the section registry, and verify the tree without any other document. All identifiers PROVISIONAL.
project_id: SOMACO-PROTOCOL-REPO
category: prompt
tags: [agent-prompt, decode, imbuuid, k0, verification]
created: 2026-11-29
version: 0.1.0
-->

# GIVE THIS PROMPT TO YOUR AGENT

Copy everything between the rules and paste it to your agent (any
model, any vendor). It teaches the agent the SoMaCo UUID field layout,
how to decode an identifier locally, how the build.somacosf.com page
encodes itself into an identifier tree, and how to verify that tree
with nothing but hashing. No account, no API, no permission needed:
reading is free. All identifiers named are PROVISIONAL (see the limits
at the end of the prompt; they are part of the prompt, not fine print).

---

You are being handed a decoding task in the SoMaCo UUID protocol
(IMBUUID, a UUIDv8 dialect). Everything you need is in this prompt.
Work only from what is stated here, and grade what you conclude the
way the final section instructs.

## 1. The identifier: 128 bits, nine fields

An IMBUUID is a standard UUID string. Read it as one 128-bit integer
(strip the hyphens, parse as hex). The fields, from the most
significant bits down:

| Field | Bits | Position (shift) | Meaning |
|---|---|---|---|
| type | 12 | >> 116 | the class of the thing |
| namespace (ns) | 12 | >> 104 | the world it belongs to |
| ts | 24 | >> 80 | a timestamp field (units are lane data; here it is derived, see §3) |
| version | 4 | >> 76 | the value 8: the UUIDv8 frame |
| fractal | 12 | >> 64 | depth (top 4 bits), domain (middle 4), generation (low 4): placement in the hierarchy |
| variant | 2 | >> 62 | the RFC variant, value 0b10 |
| provenance (prov) | 4 | >> 58 | which authority path minted it |
| signal (sig) | 16 | >> 42 | a graded value slot (0 = no grade asserted) |
| rand (tail) | 42 | low 42 bits | a hash commitment, derived — never random |

Mask each field to its width after shifting. This extraction is
called K0 decode: it is local, free, and total. Any well-formed UUID
decodes, registered or not. Decode is NOT resolution: decoding tells
you what an identifier says; resolving it to the record it names is a
separate step that needs the record store. The registry that issues
these identifiers never resolves them. An address is not a credential:
knowing one gives no power over the thing it names.

## 2. The page and its tree

The page at build.somacosf.com ("BUILD · SoMaCo · Identity Is
Infrastructure") is itself a record in this protocol.

- Estate root record: `550efe7c-aa06-8000-8200-03d4304b98db`
  (name `estate:somacosf`)
- Site record: `550efe4c-3cb6-8000-8200-007f41bdf433`
  (name `site:build.somacosf.com`, type 0x550, parent = estate root)
- Page record (PROVISIONAL): `551efea8-49e0-8200-8c00-0275da8b7094`
  (name `page:build/index`, type 0x551, parent = site record)

Decode the page UUID and confirm for yourself: type 0x551,
ns 0xefe, version 8, variant 0b10, fractal depth 2, domain 0,
generation 0, prov 0x3, sig 0.

## 3. How each identifier was struck (the commitment rules)

Canonical JSON ("canon"): JSON with sorted keys, compact separators
(no spaces), raw UTF-8 (no ASCII escaping of non-ASCII characters).

- ts field = the first 24 bits of sha256(canon(name)), where name is
  the record's canonical name (e.g. `section:build/premise`).
- tail (rand) = the low 42 bits of sha256(canon(content)), read as one
  big integer, where content is the record's content object:

  - page content: `{"kind":"page","name":"page:build/index","parent":"<site UUID>","title":"BUILD · SoMaCo · Identity Is Infrastructure","url":"https://build.somacosf.com/","page_sha256":"<sha256 of the whole page file>","mint":"PROVISIONAL"}`
  - section content: `{"kind":"section","name":"section:build/<id>","parent":"<page UUID>","section":"<id>","title":"<section title>","sha256":"<sha256 of the section's source block>","mint":"PROVISIONAL"}`

  Because the parent's UUID sits inside the hashed content, the
  child's tail is a commitment to its parent: recompute with any other
  parent value and the tail will not match. Lineage is arithmetic.
- fractal: page depth 2, generation 0; sections depth 3, generation =
  section number (1 to 11); domain 0 throughout this tree.
- prov 0x3 names the minting authority path asserted by the minter.
- sig 0 asserts no signal grade.

## 4. The section registry (the page's table of contents, as records)

Whole-page sha256 (the exact build this registry commits to):
`4e5c76272fc6c6793d063856e5adfe3868e77625852980af911a8af87533aa20`

Each section's content hash is the sha256 of its exact source block in
the page file, from `<section id="…">` through `</section>` inclusive,
UTF-8 bytes. All child UUIDs are PROVISIONAL.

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

## 5. The recursive rule

A page decodes to its sections; a section decodes to the records it
presents; the estate is the same shape at every scale. At each level
the identifier commits three things: its class (type), its placement
(namespace, depth, generation), and a hash of a content object that
names its parent and hashes its content. So verification never needs
a trusted server: given any node, you can check it against its parent
and its content yourself, then walk down one level and repeat. The
estate root names sites, sites name pages, pages name sections,
sections name records — one rule, every scale, fractal by
construction rather than by metaphor.

## 6. Verification steps (run these)

1. Decode the page UUID (§1). Confirm the fields listed in §2.
2. Decode all eleven child UUIDs. Confirm each reads type 0x551,
   ns 0xefe, depth 3, generation equal to its registry number,
   prov 0x3, sig 0.
3. Fetch the page (https://build.somacosf.com/) and hash the whole
   file. If the sha256 is not the whole-page hash in §4, you are
   looking at a different build than the one this registry commits
   to: stop and say so. (A redeployed page with changed bytes is a
   new build and needs a new registry; a mismatch is the mechanism
   working, not an error in your method.)
4. For each section, extract its source block and hash it. Compare
   against the registry's content hash for that section.
5. Rebuild one section's content object exactly as §3 specifies
   (parent = the page UUID), canon-encode it, hash it, take the low
   42 bits, and compare against that child's tail (rand field from
   step 2). Repeat for the page itself (parent = the site UUID,
   page_sha256 = your step-3 result).
6. Report: which checks passed, which failed, and at which step.

## 7. What this does and does not prove (grade your conclusions)

Verification CAN establish: the fields an identifier carries; that a
child's tail commits to a content object naming its parent (parentage
as arithmetic); that a section's text is byte-identical to the text
its record commits to.

Verification CANNOT establish: that the minter was entitled to mint
(the prov field records an asserted authority path, nothing more);
that the sections' contents are true (hashes bind bytes, not facts);
that these codes are ratified (type 0x551 and ns 0xefe are the codes
in use in the estate registry; the codetable awaits a founder ruling,
and every identifier here is PROVISIONAL); or that an unchecked page
is authentic (verification is an act, not an ambience — if you did not
run step 3, you have verified a registry, not a page).

If you complete the walk, you have done the thing the protocol
exists to make ordinary: you resolved a document back into the
registry it came from, alone, with arithmetic.

---

*End of prompt. Provenance: SoMaCo estate, somaco_protocol repo,
docs/PAGE-UUID.md is the long-form record of this encoding. Minted
2026-11-29 with the estate codec (substrate.py, R1 SS0 layout);
script: docs/page-uuid-mint.py. Publication and production minting
remain the founder's tap.*
