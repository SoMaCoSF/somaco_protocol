<!--
Ghost Catalog
SOM-DOC-10991-v1.0.0
Subject: tokens.somacosf.com hero walkthrough motion, "It opens when the evidence closes."
-->

# WALKTHROUGH — the hall activation premise as a film

- **Subject:** the hall activation premise on tokens.somacosf.com — a hall does not open when the servers arrive; it opens when the evidence closes, gate by gate, and a three-signature receipt is what turns the lights on.
- **Viewer:** a visitor landing on tokens.somacosf.com tomorrow (Tokenyard conversation) who has never seen the gate model.
- **End-state:** the viewer can say the premise back — arrival is not opening; seven gates close on evidence; three signatures sign the receipt; only then does the hall light and stream tokens.
- **Length:** 39.0 s, 1280×720, 12 fps, 468 frames, silent. MP4 (libx264 crf 20, yuv420p) + GIF (640w, palette pass) + poster.jpg (final lit-hall frame).
- **Style:** anime-inflected drawn plates — bold linework, cel shading (one shadow tone per surface), night palette on the page background #0b0e0d, cinematic pan across the hall scene. Teal = our systems and evidence. Gold #C9A227 is spent once: the hall lighting (beat 6) and the closing caption rule (beat 7). No people, no company names, no prices, no measured claims.
- **Facts source:** ~/workspace/sites/tokens/index.html (premise line, gate table, receipt interface rule, demo configuration) and ~/workspace/hall-activation/bom/example_bom.md. Every on-card claim traces to the page: 480 racks, 12 rows, DLC, InfiniBand, gates G0 design lock / G1 shell and power / G2 cooling / G3 white space and cabling / G4 rack and stack / G5 fabric bring-up / G6 burn-in and acceptance / G7 handover (substantial completion). The tokens-per-second counter is labelled a demo feed on-card, matching the page's own DEMO FEED framing — it illustrates the operator's output measure, it is not a measurement.

## Beats

| # | time | claim | picture | caption |
|---|---|---|---|---|
| 1 | 0–5 s | Hardware arriving is not a hall opening | Night. Dock door open at the left of a dark hall; rack cabinets roll in on a slow pan and take their rows | "The servers arrived." |
| 2 | 5–9 s | Arrival changes nothing by itself | The dock doors slide shut, the light slit dies, the hall sits dark and silent; one status lamp stays an empty outline | "It did not open." |
| 3 | 9–19 s | The carrying beat: gates close on evidence, not on time | Eight seals in a row, G0 to G7. Each seal lights teal as its evidence lands: a drawing sheet, a test trace, a punch item struck through, a coolant spec, a signature. One seal per ~1.1 s | "It opens when the evidence closes." |
| 4 | 19–24 s | Every gate leaves a record, and the records chain | A ledger chain draws itself across the frame, link locking into link, each lock a small teal flash | "Every gate, a record." |
| 5 | 24–29 s | The receipt is an interface: three parties sign | The receipt plate: three columns, FACILITY / COMPUTE / HALL OWNER. Three pen nibs descend in turn and sign | "Three signatures. One receipt." |
| 6 | 29–34 s | Only now does the hall light | The wide hall: rows light one by one in gold, coolant loops glow teal, fibre light pulses run the rows | (no caption — the picture carries it) |
| 7 | 34–39 s | A running hall is measured in tokens | Light streams up out of the lit hall; a counter climbs, labelled TOKENS PER SECOND · DEMO FEED. Final plate: the lit hall at night, a single gold rule, the premise as closing caption | "It opens when the evidence closes." |

## Flow

```mermaid
flowchart LR
    A["1 · servers arrive"] --> B["2 · hall stays dark"]
    B --> C["3 · eight gates close on evidence"]
    C --> D["4 · ledger chain locks"]
    D --> E["5 · three signatures, one receipt"]
    E --> F["6 · the hall lights (gold, once)"]
    F --> G["7 · tokens stream · premise plate"]
```

## Build

`render.py` — deterministic PIL frames (pure functions of frame index; per-element LCG seeds, no wall clock, no model), ffmpeg encode. Critic pass and measurements in `critic.md`.
