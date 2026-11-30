// =============================================================================
// SoMaCo flagship sprite-stack engine (Phase 1, 2026-11-29)
// -----------------------------------------------------------------------------
// A bit-exact JS port of the rustgis-sprite crate semantics
// (crates/rustgis-sprite/src/{identity,volume,slices,render,palette}.rs),
// plus a "hires" profile that runs the SAME generator structures with scaled
// parameter tables, plus two local archetypes (Page, HexCrystal).
//
// Pure-derivation core runs under Node (no DOM) for the parity check
// (engine-parity.mjs); canvas code is guarded for the browser.
//
// Render protocol constants (from render.rs, do not drift):
//   symmetric centre (w-1)/2, squash 0.75, spacing 1.0,
//   lift = round(z * spacing), nearest sampling, slices drawn ascending
//   (higher slices overwrite lower), outline the FINISHED stack once,
//   never per slice.
//
// HIRES PARAMETER TABLES (profile "hires"; crate profile keeps the exact
// Rust parameters). Silhouettes stay in family; only the ranges scale.
//   Tower:       footprint w 48..58, d 44..54; height h 64..92 (+6 alloc);
//                floor banding every 4th layer glass (z % 4 == 3) — chosen
//                because hires height is native slice count, so a 4-layer
//                pitch reads as one floor at a glance at scale 4-6x;
//                taper over the top 4 layers, inset steps of 2, chance 60;
//                roof mass frame; antenna chance 70, height 2..6, gold tip.
//   Slab:        footprint w 52..64, d 36..48; height h 10..16 (+2 alloc,
//                so 10..18 slices); top layer frame; rooftop block
//                bw 14..24, bd 10..18, chance 50 second frame layer;
//                chance 40 a second smaller rooftop block (richer roof).
//   Dome:        radius r 24..31 -> footprint 49..63 square; hemisphere
//                profile kept, z subdivided x2 (slices ~= 2*radius + 2);
//                base ring frame; single gold voxel at the apex.
//   Crane:       footprint w 52..60, d 36..44; height h 48..70 (+1 alloc);
//                legs are 2x2 columns at the four corners; braces at
//                quarter and mid height on both x ends; top beam frame
//                with gold centre row; trolley drop 10..20, gold hook.
//   PlaneMarker: footprint fixed 52 x 60; fuselage 3 wide, z 1..2;
//                wing bar 3 rows at wy 30..38; tail fin to z 5;
//                ground pad diamond radius 28, frame. Kept flat: it is a
//                ground marker.
//   Page (LOCAL archetype, discriminant 0x66 — local to this engine):
//                footprint fixed 52 x 60; sheets 44..64, one slice each;
//                every sheet a full plate: frame edge, light (7) interior;
//                chance 8 a sheet is glass (5) throughout its interior;
//                chance 12 a sheet takes the identity body colour;
//                chance 20 a sheet steps in by 1 (stepped edge texture);
//                every 8th sheet has a 2-thick frame edge (banding);
//                top sheet steps in by 3 and carries ONE gold bookmark
//                tab (3 cells along its top edge at the corner).
//                Per-sheet rotation is FORBIDDEN (slices are axis-aligned).
//   HexCrystal (LOCAL archetype, discriminant 0x77 — local to this
//                engine): footprint W 49..57 (odd), hexagonal mask;
//                height H 64..96 slices; radius shrinks in steps
//                (step length 6..10 layers; the step taper is spread
//                proportionally over the full height so the radius reaches
//                ~1 only at the top — a linear shrink exhausts the radius
//                early and leaves a needle, per the Phase 1 test shot),
//                final layers collapse to the centre column; fractal band
//                rings at 3/6/9/12 proportions of height (z = H*3/12,
//                H*6/12, H*9/12, and the sub-apex layer): band layer
//                perimeter is glass (5), the layer above it frame (6);
//                gold ONLY as the single apex voxel.
// =============================================================================

const MASK64 = (1n << 64n) - 1n;

// ---------------------------------------------------------------------------
// Palette (palette.rs). Index 0 transparent; 4 gold #C9A227 accent only.
// Out-of-range index renders magenta, mirroring the crate.
// ---------------------------------------------------------------------------
export const PALETTE = [
  [0, 0, 0, 0],
  [96, 108, 120, 255],
  [44, 122, 116, 255],
  [150, 84, 52, 255],
  [201, 162, 39, 255],
  [168, 196, 200, 255],
  [38, 42, 48, 255],
  [232, 236, 238, 255],
  [110, 88, 160, 255],
  [70, 130, 76, 255],
];
export const MAGENTA = [255, 0, 255, 255];
export function colour(idx) {
  if (idx === 0) return PALETTE[0];
  return PALETTE[idx] || MAGENTA;
}

const BODIES = [1, 2, 3, 8, 9];

// ---------------------------------------------------------------------------
// UUID helpers
// ---------------------------------------------------------------------------
export function uuidToBytes(uuid) {
  const hex = String(uuid).replace(/-/g, "");
  const out = new Uint8Array(16);
  for (let i = 0; i < 16; i++) out[i] = parseInt(hex.substr(2 * i, 2), 16);
  return out;
}

/// Top 12 bits of the UUID: (b0 << 4) | (b1 >> 4).
export function typeOf(uuidOrBytes) {
  const b = uuidOrBytes instanceof Uint8Array ? uuidOrBytes : uuidToBytes(uuidOrBytes);
  return ((b[0] << 4) | (b[1] >> 4)) & 0xfff;
}

// ---------------------------------------------------------------------------
// splitmix64 RNG — BigInt with a 64-bit mask, bit-exact vs the Rust crate.
// ---------------------------------------------------------------------------
export class Rng {
  constructor(seed) {
    this.state = BigInt(seed) & MASK64;
  }
  nextU64() {
    this.state = (this.state + 0x9e3779b97f4a7c15n) & MASK64;
    let z = this.state;
    z = ((z ^ (z >> 30n)) * 0xbf58476d1ce4e5b9n) & MASK64;
    z = ((z ^ (z >> 27n)) * 0x94d049bb133111ebn) & MASK64;
    return (z ^ (z >> 31n)) & MASK64;
  }
  /// Uniform integer in 0..n (n = 0 -> 0).
  range(n) {
    if (n === 0) return 0;
    return Number(this.nextU64() % BigInt(n));
  }
  /// Integer in lo..=hi.
  between(lo, hi) {
    return lo + this.range(hi - lo + 1);
  }
  chance(pct) {
    return this.range(100) < pct;
  }
}

function rotl64(x, r) {
  return ((x << BigInt(r)) | (x >> BigInt(64 - r))) & MASK64;
}

function le64(bytes, off) {
  let v = 0n;
  for (let i = 7; i >= 0; i--) v = (v << 8n) | BigInt(bytes[off + i]);
  return v;
}

// ---------------------------------------------------------------------------
// Archetypes. The five crate archetypes carry the crate discriminants;
// Page (0x66) and HexCrystal (0x77) are LOCAL to this engine.
// ---------------------------------------------------------------------------
export const ARCHETYPES = {
  Tower: { discriminant: 0x11 },
  Slab: { discriminant: 0x22 },
  Dome: { discriminant: 0x33 },
  Crane: { discriminant: 0x44 },
  PlaneMarker: { discriminant: 0x55 },
  Page: { discriminant: 0x66 },
  HexCrystal: { discriminant: 0x77 },
};

export function seedFrom(bytes, archetype) {
  const disc = ARCHETYPES[archetype].discriminant;
  const lo = le64(bytes, 0);
  const hi = le64(bytes, 8);
  return (lo ^ rotl64(hi, 23) ^ (BigInt(disc) << 56n)) & MASK64;
}

/// Type -> archetype (presentation mapping for the flagship pages).
/// 0x551 layer/page record -> Page; 0x559 kin/identity record -> HexCrystal;
/// 0x550 site record -> Tower (a standing tower: a presentation choice,
/// recorded in NOTES.md); unknown types default to Slab.
export function archetypeForType(type) {
  if (type === 0x551) return "Page";
  if (type === 0x559) return "HexCrystal";
  if (type === 0x550) return "Tower";
  return "Slab";
}

// ---------------------------------------------------------------------------
// Volume — mirrors volume.rs. Index (z * depth + y) * width + x.
// ---------------------------------------------------------------------------
export class Volume {
  constructor(w, d, h) {
    this.w = w;
    this.d = d;
    this.h = h;
    this.cells = new Uint8Array(w * d * h);
  }
  idx(x, y, z) {
    return (z * this.d + y) * this.w + x;
  }
  get(x, y, z) {
    if (x < 0 || y < 0 || z < 0 || x >= this.w || y >= this.d || z >= this.h) return 0;
    return this.cells[this.idx(x, y, z)];
  }
  set(x, y, z, v) {
    if (x < 0 || y < 0 || z < 0 || x >= this.w || y >= this.d || z >= this.h) return;
    this.cells[this.idx(x, y, z)] = v;
  }
  filled(x, y, z) {
    return this.get(x, y, z) !== 0;
  }
  filledCount() {
    let n = 0;
    for (let i = 0; i < this.cells.length; i++) if (this.cells[i] !== 0) n++;
    return n;
  }
  fillBox(x0, y0, x1, y1, z, v) {
    const yMax = Math.min(y1, this.d - 1);
    const xMax = Math.min(x1, this.w - 1);
    for (let y = y0; y <= yMax; y++)
      for (let x = x0; x <= xMax; x++) this.set(x, y, z, v);
  }
  fillColumn(x, y, z0, z1, v) {
    const zMax = Math.min(z1, this.h - 1);
    for (let z = z0; z <= zMax; z++) this.set(x, y, z, v);
  }
  topLayer() {
    for (let z = this.h - 1; z >= 0; z--) {
      for (let y = 0; y < this.d; y++)
        for (let x = 0; x < this.w; x++) if (this.filled(x, y, z)) return z;
    }
    return -1;
  }
}

// ---------------------------------------------------------------------------
// Generators. Each takes (rng, P) where P is the profile parameter table.
// The "crate" tables reproduce identity.rs call-for-call (same RNG call
// ORDER — parity depends on it); the "hires" tables scale the ranges.
// ---------------------------------------------------------------------------
function genTower(rng, P) {
  const w = rng.between(P.w[0], P.w[1]);
  const d = rng.between(P.d[0], P.d[1]);
  const h = rng.between(P.h[0], P.h[1]);
  const body = BODIES[rng.range(BODIES.length)];
  const v = new Volume(w, d, h + P.alloc);
  for (let z = 0; z < h; z++) {
    const idx = z % P.bandPitch === P.bandPitch - 1 ? 5 : body;
    let inset = 0;
    if (P.taperLayers > 0 && z >= h - P.taperLayers) {
      if (rng.chance(P.taperChance)) inset = P.taperStep * (z - (h - P.taperLayers) + 1);
    } else if (P.taperLayers === 0 && z >= h - 2) {
      // crate form: per-layer chance, unit inset, top two layers
      if (rng.chance(50)) inset = 1;
    }
    if (inset === 0 || (w > 2 * inset && d > 2 * inset)) {
      v.fillBox(inset, inset, w - 1 - inset, d - 1 - inset, z, idx);
    }
  }
  v.set(w >> 1, d >> 1, h, 6);
  if (rng.chance(70)) {
    const ah = rng.between(P.antenna[0], P.antenna[1]);
    for (let z = h; z < h + ah; z++) v.set(w >> 1, d >> 1, z, 6);
    v.set(w >> 1, d >> 1, h + ah, 4);
  }
  return v;
}

function genSlab(rng, P) {
  const w = rng.between(P.w[0], P.w[1]);
  const d = rng.between(P.d[0], P.d[1]);
  const h = rng.between(P.h[0], P.h[1]);
  const body = BODIES[rng.range(BODIES.length)];
  const v = new Volume(w, d, h + 2);
  for (let z = 0; z < h; z++) {
    v.fillBox(0, 0, w - 1, d - 1, z, z === h - 1 ? 6 : body);
  }
  const bw = rng.between(P.bw[0], P.bw[1]);
  const bd = rng.between(P.bd[0], P.bd[1]);
  const ox = rng.range(w - bw);
  const oy = rng.range(d - bd);
  v.fillBox(ox, oy, ox + bw - 1, oy + bd - 1, h, body);
  if (rng.chance(50)) v.fillBox(ox, oy, ox + bw - 1, oy + bd - 1, h + 1, 6);
  if (P.extraRoof) {
    if (rng.chance(40)) {
      const bw2 = rng.between(P.bw[0], P.bw[1]);
      const bd2 = rng.between(P.bd[0], P.bd[1]);
      const ox2 = rng.range(w - bw2);
      const oy2 = rng.range(d - bd2);
      v.fillBox(ox2, oy2, ox2 + bw2 - 1, oy2 + bd2 - 1, h, 5);
    }
  }
  return v;
}

function genDome(rng, P) {
  const r = rng.between(P.r[0], P.r[1]);
  const size = 2 * r + 1;
  const body = BODIES[rng.range(BODIES.length)];
  const sub = P.subdivide; // z subdivision factor (crate 1, hires 2)
  const hSteps = (r + 1) * sub;
  const v = new Volume(size, size, hSteps + 2);
  v.fillBox(0, 0, size - 1, size - 1, 0, 6);
  for (let sz = 1; sz <= hSteps; sz++) {
    const t = sz / hSteps;
    const rz = Math.ceil(r * Math.sqrt(Math.max(0, 1 - t * t)));
    for (let y = 0; y < size; y++) {
      for (let x = 0; x < size; x++) {
        const dx = x - r;
        const dy = y - r;
        if (dx * dx + dy * dy <= rz * rz) {
          v.set(x, y, sz, sz === hSteps ? 4 : body);
        }
      }
    }
  }
  return v;
}

function genCrane(rng, P) {
  const w = rng.between(P.w[0], P.w[1]);
  const d = rng.between(P.d[0], P.d[1]);
  const h = rng.between(P.h[0], P.h[1]);
  const frame = 6;
  const accent = 4;
  const v = new Volume(w, d, h + 1);
  const leg = P.leg; // leg thickness (crate 1, hires 2)
  for (const lx of [0, w - leg]) {
    for (const ly of [0, d - leg]) {
      for (let yy = ly; yy < ly + leg; yy++)
        for (let xx = lx; xx < lx + leg; xx++) v.fillColumn(xx, yy, 0, h - 2, frame);
    }
  }
  const braceRows = P.braces === 2 ? [h >> 2, h >> 1] : [h >> 1];
  for (const bz of braceRows) {
    for (let x = 0; x < w; x++) {
      const atEnd =
        leg === 1 ? x === 0 || x === w - 1 : x < leg || x >= w - leg;
      if (atEnd) v.fillBox(x, 0, x, d - 1, bz, frame);
    }
  }
  for (let x = 0; x < w; x++) {
    for (let k = 0; k < leg; k++) {
      v.set(x, k, h - 1, frame);
      v.set(x, d - 1 - k, h - 1, frame);
    }
    v.set(x, d >> 1, h - 1, accent);
  }
  const tx = rng.between(2, w - 3);
  const drop = rng.between(P.drop[0], P.drop[1]);
  for (let z = h - 1 - drop; z < h - 1; z++) v.set(tx, d >> 1, z, frame);
  v.set(tx, d >> 1, h - 1 - drop, accent);
  v.set(tx, d >> 1, h - 2 - drop, accent);
  return v;
}

function genPlaneMarker(rng, P) {
  const w = P.w;
  const d = P.d;
  const body = BODIES[rng.range(BODIES.length)];
  const v = new Volume(w, d, P.height);
  const cx = w >> 1;
  const half = P.fuseHalf; // fuselage half-width (crate 0, hires 1)
  for (let y = 1; y < d - 1; y++) {
    for (let dx = -half; dx <= half; dx++) {
      v.set(cx + dx, y, 1, body);
      v.set(cx + dx, y, 2, body);
    }
  }
  v.set(cx, d - 1, 1, 4);
  const wy = rng.between(P.wingY[0], P.wingY[1]);
  for (let x = 0; x < w; x++) {
    for (let dy = 0; dy < P.wingThick; dy++) v.set(x, wy + dy, 1, body);
  }
  v.set(0, wy, 1, 4);
  v.set(w - 1, wy, 1, 4);
  v.set(cx, 1, 3, body);
  v.set(cx, 1, 4, 4);
  if (P.height > 5) v.set(cx, 1, 5, 4);
  v.set(cx, 0, 1, body);
  v.set(cx - 1, 0, 1, body);
  v.set(cx + 1, 0, 1, body);
  for (let x = 0; x < w; x++) {
    for (let y = 0; y < d; y++) {
      if (Math.abs(x - cx) + Math.abs(y - (d >> 1)) <= P.padRadius) {
        if (!v.filled(x, y, 0)) v.set(x, y, 0, 6);
      }
    }
  }
  return v;
}

// Page — LOCAL archetype (discriminant 0x66). Layered sheet-stack.
function genPage(rng) {
  const w = 52;
  const d = 60;
  const sheets = rng.between(44, 64);
  const body = BODIES[rng.range(BODIES.length)];
  const v = new Volume(w, d, sheets + 1);
  for (let z = 0; z < sheets; z++) {
    const isTop = z === sheets - 1;
    let inset = isTop ? 3 : 0;
    let interior = 7;
    if (!isTop) {
      if (rng.chance(8)) interior = 5;
      else if (rng.chance(12)) interior = body;
      if (rng.chance(20)) inset = 1;
    }
    const edge = z % 8 === 7 ? 2 : 1; // every 8th sheet: 2-thick frame edge
    for (let y = inset; y < d - inset; y++) {
      for (let x = inset; x < w - inset; x++) {
        const onEdge =
          x - inset < edge || y - inset < edge ||
          x >= w - inset - edge || y >= d - inset - edge;
        v.set(x, y, z, onEdge ? 6 : interior);
      }
    }
    if (isTop) {
      // ONE gold bookmark tab: 3 cells along the top edge, at the corner.
      v.set(w - inset - 3, inset, z, 4);
      v.set(w - inset - 2, inset, z, 4);
      v.set(w - inset - 1, inset, z, 4);
    }
  }
  return v;
}

// HexCrystal — LOCAL archetype (discriminant 0x77). Hexagonal tapering
// crystal with fractal band rings at 3/6/9/12 proportions of height.
function hexInside(dx, dy, r) {
  const ax = Math.abs(dx);
  const ay = Math.abs(dy);
  return ax <= r && ay <= r && ax + ay <= Math.floor(r * 1.5);
}
function genHexCrystal(rng) {
  const size = 2 * rng.between(24, 28) + 1; // 49..57, odd
  const H = rng.between(64, 96);
  const body = BODIES[rng.range(BODIES.length)];
  const stepLen = rng.between(6, 10);
  const R = (size - 1) >> 1;
  const c = R;
  const v = new Volume(size, size, H + 1);
  const bandAt = (z) => {
    // ring bands at the 3/6/9/12 proportions of height
    const marks = [Math.round((H * 3) / 12), Math.round((H * 6) / 12), Math.round((H * 9) / 12), H - 2];
    return marks.includes(z) ? "glass" : marks.includes(z - 1) ? "frame" : null;
  };
  const totalSteps = Math.ceil(H / stepLen);
  for (let z = 0; z < H; z++) {
    const step = Math.floor(z / stepLen);
    // Taper spread over the full height: radius reaches ~1 at the top.
    let rz = R - Math.round((step * (R - 1)) / totalSteps);
    // final stretch collapses to the centre column
    if (z >= H - 3) rz = Math.min(rz, H - 1 - z <= 0 ? 0 : 1);
    if (rz < 0) rz = 0;
    const band = bandAt(z);
    for (let y = 0; y < size; y++) {
      for (let x = 0; x < size; x++) {
        const dx = x - c;
        const dy = y - c;
        if (!hexInside(dx, dy, rz)) continue;
        const perimeter =
          !hexInside(dx + 1, dy, rz) || !hexInside(dx - 1, dy, rz) ||
          !hexInside(dx, dy + 1, rz) || !hexInside(dx, dy - 1, rz);
        let idx = body;
        if (band === "glass" && perimeter) idx = 5;
        else if (band === "frame" && perimeter) idx = 6;
        v.set(x, y, z, idx);
      }
    }
  }
  // Gold ONLY as the single apex voxel (as the crate dome does).
  v.set(c, c, H - 1, 4);
  return v;
}

// ---------------------------------------------------------------------------
// Profile parameter tables
// ---------------------------------------------------------------------------
const PARAMS = {
  crate: {
    Tower: { w: [5, 8], d: [5, 8], h: [12, 22], alloc: 4, bandPitch: 4, taperLayers: 0, taperChance: 50, taperStep: 1, antenna: [1, 3] },
    Slab: { w: [10, 14], d: [6, 9], h: [3, 6], bw: [3, 5], bd: [2, 4], extraRoof: false },
    Dome: { r: [4, 7], subdivide: 1 },
    Crane: { w: [12, 15], d: [5, 7], h: [10, 14], leg: 1, braces: 1, drop: [3, 6] },
    PlaneMarker: { w: 11, d: 13, height: 5, fuseHalf: 0, wingY: [6, 8], wingThick: 1, padRadius: 6 },
  },
  hires: {
    Tower: { w: [48, 58], d: [44, 54], h: [64, 92], alloc: 6, bandPitch: 4, taperLayers: 4, taperChance: 60, taperStep: 2, antenna: [2, 6] },
    Slab: { w: [52, 64], d: [36, 48], h: [10, 16], bw: [14, 24], bd: [10, 18], extraRoof: true },
    Dome: { r: [24, 31], subdivide: 2 },
    Crane: { w: [52, 60], d: [36, 44], h: [48, 70], leg: 2, braces: 2, drop: [10, 20] },
    PlaneMarker: { w: 52, d: 60, height: 6, fuseHalf: 1, wingY: [30, 38], wingThick: 3, padRadius: 28 },
  },
};

const GENERATORS = {
  Tower: genTower,
  Slab: genSlab,
  Dome: genDome,
  Crane: genCrane,
  PlaneMarker: genPlaneMarker,
  Page: (rng) => genPage(rng),
  HexCrystal: (rng) => genHexCrystal(rng),
};

/// Derive the volume for an identity under an archetype.
/// profile: "crate" (exact Rust parameters; the parity profile) or
/// "hires" (scaled parameter tables). Page and HexCrystal are local
/// archetypes and always use their hires tables.
export function volumeFromIdentity(bytes, archetype, profile = "crate") {
  const b = bytes instanceof Uint8Array ? bytes : uuidToBytes(bytes);
  const rng = new Rng(seedFrom(b, archetype));
  if (archetype === "Page" || archetype === "HexCrystal") {
    return GENERATORS[archetype](rng);
  }
  const P = PARAMS[profile][archetype];
  return GENERATORS[archetype](rng, P);
}

// ---------------------------------------------------------------------------
// Slicing (slices.rs): count = top filled layer + 1; slice z is the
// cross-section at layer z; pixel (x, y) = voxel (x, y, z) via the palette.
// ---------------------------------------------------------------------------
export function sliceVolume(volume) {
  const top = volume.topLayer();
  const count = top + 1;
  const sw = volume.w;
  const sh = volume.d;
  const indices = new Uint8Array(count * sw * sh);
  const rgba = new Uint8Array(count * sw * sh * 4);
  for (let z = 0; z < count; z++) {
    for (let y = 0; y < sh; y++) {
      for (let x = 0; x < sw; x++) {
        const idx = volume.get(x, y, z);
        const p = z * sw * sh + y * sw + x;
        indices[p] = idx;
        if (idx !== 0) {
          const c = colour(idx);
          rgba[p * 4] = c[0];
          rgba[p * 4 + 1] = c[1];
          rgba[p * 4 + 2] = c[2];
          rgba[p * 4 + 3] = c[3];
        }
      }
    }
  }
  return { sliceWidth: sw, sliceHeight: sh, count, indices, rgba };
}

// ---------------------------------------------------------------------------
// Canvas stack renderer (browser only). Slices are pre-rendered ONCE to
// offscreen canvases; per angle (quantized to 5-degree steps, cached) the
// finished stack is rendered once to an offscreen canvas and outlined
// ONCE: the stack's silhouette is stamped in frame colour at the 8
// neighbouring offsets of one source pixel x scale, behind the slices.
// ---------------------------------------------------------------------------
export const SQUASH = 0.75;
export const SPACING = 1.0;
export const FRAME_RGBA = "rgb(38,42,48)";

export function quantizeAngle(angleRad, stepDeg = 5) {
  const step = (stepDeg * Math.PI) / 180;
  return Math.round(angleRad / step) * step;
}

const HAS_DOM = typeof document !== "undefined";

export function makeStack(volume, opts = {}) {
  const scale = opts.scale || 4;
  const slices = sliceVolume(volume);
  const stack = {
    volume,
    slices,
    scale,
    count: slices.count,
    width: volume.w,
    depth: volume.d,
    height: volume.h,
    _sliceCanvases: null,
    _angleCache: new Map(),
  };
  if (!HAS_DOM) {
    stack.draw = () => {};
    return stack;
  }
  const sw = slices.sliceWidth;
  const sh = slices.sliceHeight;
  stack._sliceCanvases = [];
  for (let z = 0; z < slices.count; z++) {
    const cv = document.createElement("canvas");
    cv.width = sw;
    cv.height = sh;
    const cx2 = cv.getContext("2d");
    const img = cx2.createImageData(sw, sh);
    img.data.set(slices.rgba.subarray(z * sw * sh * 4, (z + 1) * sw * sh * 4));
    cx2.putImageData(img, 0, 0);
    stack._sliceCanvases.push(cv);
  }
  function renderAngle(angleRad) {
    const q = quantizeAngle(angleRad, 5);
    const key = Math.round((q * 180) / Math.PI);
    if (stack._angleCache.has(key)) return stack._angleCache.get(key);
    const cos = Math.cos(q);
    const sin = Math.sin(q);
    const ex = (Math.abs(sw * cos) + Math.abs(sh * sin)) * scale;
    const ey = (Math.abs(sw * sin) + Math.abs(sh * cos)) * scale * SQUASH;
    const liftTotal = Math.round((slices.count - 1) * SPACING) * scale;
    const pad = scale + 2;
    const cw = Math.ceil(ex) + pad * 2;
    const ch = Math.ceil(ey) + liftTotal + pad * 2;
    const anchorX = pad + Math.ceil(ex) / 2;
    const anchorY = pad + liftTotal + Math.ceil(ey) / 2; // ground-slice centre
    const cv = document.createElement("canvas");
    cv.width = cw;
    cv.height = ch;
    const ctx = cv.getContext("2d");
    ctx.imageSmoothingEnabled = false;
    // Draw the finished stack (slices ascending) into an offscreen first,
    // so the outline is computed from the FINISHED silhouette.
    const body = document.createElement("canvas");
    body.width = cw;
    body.height = ch;
    const btx = body.getContext("2d");
    btx.imageSmoothingEnabled = false;
    for (let z = 0; z < slices.count; z++) {
      const lift = Math.round(z * SPACING) * scale;
      btx.save();
      btx.translate(anchorX, anchorY - lift);
      btx.scale(1, SQUASH);
      btx.rotate(q);
      btx.drawImage(stack._sliceCanvases[z], (-sw * scale) / 2, (-sh * scale) / 2, sw * scale, sh * scale);
      btx.restore();
    }
    // Silhouette: the finished stack's alpha, filled with frame colour.
    const sil = document.createElement("canvas");
    sil.width = cw;
    sil.height = ch;
    const stx = sil.getContext("2d");
    stx.drawImage(body, 0, 0);
    stx.globalCompositeOperation = "source-in";
    stx.fillStyle = FRAME_RGBA;
    stx.fillRect(0, 0, cw, ch);
    // Outline pass: silhouette at the 8 neighbouring offsets, ONCE,
    // behind the finished stack.
    for (let dy = -1; dy <= 1; dy++) {
      for (let dx = -1; dx <= 1; dx++) {
        if (dx === 0 && dy === 0) continue;
        ctx.drawImage(sil, dx * scale, dy * scale);
      }
    }
    ctx.drawImage(body, 0, 0);
    const out = { canvas: cv, anchorX, anchorY };
    stack._angleCache.set(key, out);
    return out;
  }
  stack.renderAngle = renderAngle;
  /// Draw the stack with its ground-slice centre at (x, y).
  stack.draw = function (ctx, x, y, angleRad) {
    const r = renderAngle(angleRad || 0);
    ctx.drawImage(r.canvas, Math.round(x - r.anchorX), Math.round(y - r.anchorY));
  };
  return stack;
}
