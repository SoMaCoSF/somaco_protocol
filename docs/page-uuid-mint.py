#!/usr/bin/env python3
"""
page-uuid-mint.py — mint the PROVISIONAL page + section UUIDs for the
build.somacosf.com presentation page, using the estate's real codec
(~/workspace/substrate/substrate.py, the R1 SS0 layout).

Discipline (documented in PAGE-UUID.md):
  - type 0x551 (LAYER) for the page and its sections: the type code the
    live estate registry uses for pages under a site (e.g.
    "page:geohex/index" under "site:geohex.somacosf.com").
  - namespace 0xefe as a CONSTANT: the namespace value observed in the
    estate registry's own records (dereferenced from registry.json,
    2026-11-29). No label fold reproduces it among the labels tested;
    it is carried as the registry's constant, not explained further.
  - lineage by hash: each record's tail is substrate tail "sha256-low42"
    over canon(content), and content INCLUDES the parent UUID. A child's
    rand42 therefore recomputes only from a content object that names
    its parent: the child carries the parent's hash commitment.
  - ts_field: deterministic, first 24 bits of sha256(canon(name)).
    This build's convention; the ts slot is a field, lanes carry units.
  - fractal: depth page=2, section=3 (estate root 0, site 1);
    domain 0 (no ratified codetable assigns a domain nibble to
    documents); generation = section index 1..11, page 0.
  - prov 0x3 (CLAUDE) per substrate.py's PROV table: the minting
    authority path for this agent run.
  - sig 0 under sha256-low42: no signal grade asserted.

ALL OUTPUTS ARE PROVISIONAL. Production minting waits on the founder's
three rulings (dialect pin, codetable revision, mint authority).
Stdlib + substrate.py only. Run: python3 page-uuid-mint.py [path-to-index.html]
"""
import hashlib
import json
import re
import sys

sys.path.insert(0, "/home/hatch/workspace/substrate")
import substrate as S

PAGE_PATH = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/hatch/workspace/sites/build/index.html"
SITE_PARENT = "550efe4c-3cb6-8000-8200-007f41bdf433"  # site:build.somacosf.com

LANE = {"id": "page-uuid-build", "type": "0x551",
        "ns": {"kind": "constant", "value": "0xefe"},
        "tail": "sha256-low42"}


def ts_from_name(name):
    return int(hashlib.sha256(S.canon(name).encode("utf-8"))
               .hexdigest()[:6], 16)


def main():
    raw = open(PAGE_PATH, "rb").read()
    html = raw.decode("utf-8")
    page_sha = hashlib.sha256(raw).hexdigest()

    page_content = {
        "kind": "page", "name": "page:build/index", "parent": SITE_PARENT,
        "title": "BUILD · SoMaCo · Identity Is Infrastructure",
        "url": "https://build.somacosf.com/", "page_sha256": page_sha,
        "mint": "PROVISIONAL"}
    page_uuid = S.mint(
        LANE, ts_field=ts_from_name(page_content["name"]),
        fractal=S.fractal_pack(2, 0, 0), content=page_content,
        prov=S.PROV["CLAUDE"])

    blocks = re.findall(r'<section id="([a-z]+)">.*?</section>',
                        html, re.S)
    sections = []
    for i, m in enumerate(re.finditer(
            r'<section id="([a-z]+)">(.*?)</section>', html, re.S), 1):
        sid, block = m.group(1), m.group(0)
        h2 = re.search(r"<h2>(.*?)</h2>", block, re.S)
        title = re.sub(r"<[^>]+>", "", h2.group(1)).strip() if h2 else ""
        sec_sha = hashlib.sha256(block.encode("utf-8")).hexdigest()
        content = {"kind": "section", "name": "section:build/%s" % sid,
                   "parent": page_uuid, "section": sid, "title": title,
                   "sha256": sec_sha, "mint": "PROVISIONAL"}
        u = S.mint(LANE, ts_field=ts_from_name(content["name"]),
                   fractal=S.fractal_pack(3, 0, i), content=content,
                   prov=S.PROV["CLAUDE"])
        # verify: K0 decode + tail recompute from the content object
        d = S.decode(u)
        sig, rand = S.TAILS["sha256-low42"](content)
        assert d["rand"] == rand and d["type"] == 0x551 \
            and d["ns"] == 0xefe and d["depth"] == 3 \
            and d["generation"] == i, (sid, d)
        sections.append({"index": i, "section": sid, "title": title,
                         "uuid": u, "sha256": sec_sha,
                         "name": content["name"]})

    d = S.decode(page_uuid)
    sig, rand = S.TAILS["sha256-low42"](page_content)
    assert d["rand"] == rand and d["depth"] == 2
    out = {"page": {"uuid": page_uuid, "name": page_content["name"],
                    "parent": SITE_PARENT, "page_sha256": page_sha,
                    "decode": d},
           "sections": sections, "mint": "PROVISIONAL"}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
