#!/usr/bin/env python3
"""
flagship-mint.py — mint the PROVISIONAL gallery record + iteration child
UUIDs for the flagship iteration gallery, using the estate's real codec
(~/workspace/substrate/substrate.py, the R1 SS0 layout), following the
discipline of docs/page-uuid-mint.py exactly:

  - type 0x551 (LAYER) for the gallery and its iterations: the type code
    the live estate registry uses for pages under a site.
  - namespace 0xefe as a CONSTANT (observed in the estate registry's own
    records; carried, not explained).
  - lineage by hash: each record's tail is substrate tail "sha256-low42"
    over canon(content), and content INCLUDES the parent UUID.
  - ts_field: first 24 bits of sha256(canon(name)).
  - fractal: gallery depth 2 (estate root 0, site 1), iterations depth 3;
    domain 0; generation = iteration number 1..N, gallery 0.
  - prov 0x3 (CLAUDE); sig 0 (no signal grade asserted).

One deliberate difference from the page mint, stated openly: the page
record commits to the page FILE's sha256. The gallery record cannot do
that — the gallery file prints the gallery's own UUID, so its hash
cannot be an input to its own mint. Instead the gallery content commits
to a MANIFEST hash: sha256 over canon of the sorted iteration entries
(name, file, sha256, bytes). The iteration files' hashes are therefore
bound into the gallery's tail transitively, and every iteration child
additionally carries its own file's sha256 in its own content object.
Nothing is hidden by this substitution; it is the same commitment one
level removed, and the reason is arithmetic, not convenience.

ALL OUTPUTS ARE PROVISIONAL. Production minting waits on the founder's
three rulings (dialect pin, codetable revision, mint authority).
Stdlib + substrate.py only. Run: python3 flagship-mint.py
Prints the registry as JSON on stdout; asserts decode + tail equality
for every record before printing (a wrong registry cannot print).
"""
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, "/home/hatch/workspace/substrate")
import substrate as S

HERE = os.path.dirname(os.path.abspath(__file__))
ITER_DIR = os.path.join(HERE, "iterations")
SITE_PARENT = "550efe4c-3cb6-8000-8200-007f41bdf433"  # site:build.somacosf.com

LANE = {"id": "page-uuid-build", "type": "0x551",
        "ns": {"kind": "constant", "value": "0xefe"},
        "tail": "sha256-low42"}


def ts_from_name(name):
    return int(hashlib.sha256(S.canon(name).encode("utf-8"))
               .hexdigest()[:6], 16)


def verify(uuid, content, depth, generation):
    d = S.decode(uuid)
    sig, rand = S.TAILS["sha256-low42"](content)
    assert d["rand"] == rand and d["type"] == 0x551 \
        and d["ns"] == 0xefe and d["depth"] == depth \
        and d["generation"] == generation, (content.get("name"), d)
    return d


def main():
    files = sorted(f for f in os.listdir(ITER_DIR)
                   if re.fullmatch(r"iter-\d{2}-[a-z0-9-]+\.html", f))
    assert files, "no iteration files found in %s" % ITER_DIR
    entries = []
    for i, fn in enumerate(files, 1):
        raw = open(os.path.join(ITER_DIR, fn), "rb").read()
        slug = re.fullmatch(r"iter-\d{2}-([a-z0-9-]+)\.html", fn).group(1)
        entries.append({
            "index": i, "slug": slug, "file": "iterations/" + fn,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "bytes": len(raw)})

    manifest_sha = hashlib.sha256(
        S.canon(entries).encode("utf-8")).hexdigest()

    gallery_content = {
        "kind": "gallery", "name": "page:build/flagship",
        "parent": SITE_PARENT,
        "title": "FLAGSHIP · the iteration gallery",
        "path": "interactives/flagship/gallery.html",
        "manifest_sha256": manifest_sha, "mint": "PROVISIONAL"}
    gallery_uuid = S.mint(
        LANE, ts_field=ts_from_name(gallery_content["name"]),
        fractal=S.fractal_pack(2, 0, 0), content=gallery_content,
        prov=S.PROV["CLAUDE"])
    gd = verify(gallery_uuid, gallery_content, 2, 0)

    iterations = []
    for e in entries:
        name = "iteration:build/flagship/%s" % e["slug"]
        content = {"kind": "iteration", "name": name,
                   "parent": gallery_uuid, "slug": e["slug"],
                   "file": e["file"], "sha256": e["sha256"],
                   "bytes": e["bytes"], "mint": "PROVISIONAL"}
        u = S.mint(LANE, ts_field=ts_from_name(name),
                   fractal=S.fractal_pack(3, 0, e["index"]),
                   content=content, prov=S.PROV["CLAUDE"])
        d = verify(u, content, 3, e["index"])
        iterations.append({**e, "name": name, "uuid": u, "decode": d})

    out = {"gallery": {"uuid": gallery_uuid,
                       "name": gallery_content["name"],
                       "parent": SITE_PARENT,
                       "manifest_sha256": manifest_sha,
                       "decode": gd},
           "iterations": iterations, "mint": "PROVISIONAL"}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
