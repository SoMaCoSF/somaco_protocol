<!-- SOM-DOC-UNASSIGNED-v1.0.0 · PLATE · estate-explorer · Ghost Catalog header (stamp unassigned, per PRD precedent in this repo; parent assigns) -->

# PLATE — THE ESTATE EXPLORER

The breadth of the estate as a thing you can touch: one hex cell per project in
the Vercel census, filterable by domain family and production state, searchable
by name or domain, clickable into a detail panel. The counts header is computed
in the page from the embedded data on every render, so the page cannot claim
more than its own data holds.

```mermaid
flowchart LR
  C["vercel-census.md<br/>full 192-project table"] -->|build.py parse| J["embedded JSON<br/>192 rows · 162 domains"]
  J --> H["estate-explorer.html<br/>one file · no CDN · no fetch"]
  H --> V["counts header recomputed<br/>from the data on every filter"]
```

## Data source (the only one)

- `~/workspace/estate-presentation/vercel-census.md` — the "Full project table
  (192)" section, parsed whole by `build.py` in this directory. No other file,
  registry, or live API was consulted. Nothing in the page is fetched at view
  time; the table is embedded as JSON in the HTML.
- Per row the parse keeps: project name, custom domain list (the census marker
  `*(vercel.app only)*` becomes an empty list), latest production state
  (READY / ERROR / BLOCKED / NONE for "NO PRODUCTION DEPLOYMENT"), and its date.
- Domain family is a suffix rule, applied per domain: ends with `somacosf.com`
  → somacosf; ends with `says.com` → says; anything else custom → other; no
  custom domains → vercel.app-only. A cross-check ran a second rule (the five
  domains the census prose names as "other" forced to other): the two rules
  agree on all 162 domains, per domain, zero disagreements. (The apparent edge
  case, shit.losangelessages.com, suffix-matches neither family: the host ends
  in "ssays.com", not "says.com".)
- A project whose domains span two families appears under both family filters;
  the page says so in its own note line. Filter chip counts are project counts
  and therefore overlap by design (81 somacosf + 12 says + 5 other = 98
  memberships over 94 projects with custom domains).

## Reconciliation — parsed vs census headline

| Measure | Census headline | Parsed from the table | Verdict |
|---|---|---|---|
| Projects | 192 | 192 | MATCH |
| Custom domains | 162 | 162 | MATCH |
| somacosf family | 101 | 101 | MATCH |
| says family | 56 | 56 | MATCH |
| other | 5 | 5 | MATCH |
| READY | 178 | 178 | MATCH |
| ERROR | 5 | 5 | MATCH |
| BLOCKED | 2 | 2 | MATCH |
| No production deployment | 7 | 7 | MATCH |
| Projects with ≥1 custom domain | 94 | 94 | MATCH |
| Projects vercel.app-only | 98 | 98 | MATCH |

One disagreement inside the census file itself, reported and not adjusted:
the census Notes prose says the three re-fetched projects carry full lists of
13 (says-hub), 24 (startup-growth-wiki), and 14 (ca-sonomasays) domains; the
table rows themselves carry 12, 23, and 13. The table still sums to exactly
162, matching the headline, so the explorer embeds the table as printed. The
prose counts are the odd side out; neither side was edited.

## Verification (all run 2026-11-29, this build)

- **Headless count check** (puppeteer-core, Chrome 157, fresh page per view):
  default view renders 192 cells for 192 data rows; the counts header reads
  "SHOWING 192 / 192 · READY 178 · ERROR 5 · BLOCKED 2 · NO PRODUCTION 7 ·
  CUSTOM DOMAINS IN VIEW 162", recomputed live.
- **Filter probes** (fresh loads via URL hash, the same mechanism the page
  exposes): state ERROR → 5 cells (elemental-sandbox-game, hexlab, popsoc,
  somacosf-popsoc, uuid); BLOCKED → 2 (citysays, dominos); NONE → 7 (dc-report,
  popsoc-hub, popsoc-iter, popsoc-templates, prospect-strip, somaco-atlas,
  somaco-trajectory); family vercel → 98; says → 12 projects; other → 5;
  search "spoc" → 12 (eleven spoc-* projects plus says-spoc, matched on its
  spoc.* domains); combined somacosf + ERROR → 1 (hexlab). Every probe matched
  a hand count against the census table.
- **Click check**: clicking the "app" cell fills the panel with READY ·
  2026-08-11, family somacosf, and its 7 domains, each tagged SOMACOSF.
- **Screenshots** (local shot CLI, 1280×900, read back by eye):
  `shot-default.png` — full field renders, READY cells emerald, BLOCKED cells
  in the burnt register, the hatched NO PROD cell (dc-report) visible, counts
  bar and chips legible, panel parked at "Open a cell". `shot-error.png` —
  the ERROR filter view: 5 rust cells, gold ERROR chip, counts bar recomputed
  to the filtered set, footer visible. Long project names wrap mid-word inside
  their hexes at this density; legible, accepted.
- **Keyboard**: cells are native buttons (Tab / Enter), search is a labelled
  input, filter chips are buttons with aria-pressed, Esc clears the selection,
  focus rings are gold and visible.

## Files

- `estate-explorer.html` — the interactive (32,387 B, self-contained).
- `build.py` — the parser/generator; rerunning it reproduces the HTML from
  the census and prints the reconciliation counts.
- `shot-default.png`, `shot-error.png` — verification frames.
- Not deployed, build page untouched, nothing pushed.
