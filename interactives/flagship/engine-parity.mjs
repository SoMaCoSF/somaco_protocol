// engine-parity.mjs — Phase 1 parity gate (2026-11-29).
// Runs the Rust example dump_volume (the crate is the source of truth),
// computes the same 15 lines from engine.js (profile "crate"), and diffs.
// Usage: node engine-parity.mjs   (exit 0 iff 15/15 identical)
import { execFileSync } from "node:child_process";
import { uuidToBytes, volumeFromIdentity } from "./engine.js";

const UUIDS = [
  "551efea8-49e0-8200-8c00-0275da8b7094",
  "559efef5-d8cd-8000-8200-0341203e5c3f",
  "559efe16-e059-8000-8200-021a84f8ecb4",
];
const ARCHETYPES = ["Tower", "Slab", "Dome", "Crane", "PlaneMarker"];

const MASK = (1n << 64n) - 1n;
function fnv1a64(cells) {
  let hash = 0xcbf29ce484222325n;
  for (const b of cells) {
    hash ^= BigInt(b);
    hash = (hash * 0x100000001b3n) & MASK;
  }
  return hash.toString(16).padStart(16, "0");
}

const env = { ...process.env, PATH: `${process.env.HOME}/.cargo/bin:${process.env.PATH}` };
const rustOut = execFileSync(
  "cargo",
  ["run", "--quiet", "--example", "dump_volume"],
  {
    cwd: `${process.env.HOME}/workspace/rustgis-sprite-stacking/crates/rustgis-sprite`,
    env,
    encoding: "utf8",
  }
).trim().split("\n");

const jsLines = [];
for (const u of UUIDS) {
  const bytes = uuidToBytes(u);
  for (const a of ARCHETYPES) {
    const v = volumeFromIdentity(bytes, a, "crate");
    jsLines.push(`${u} ${a} ${v.w} ${v.d} ${v.h} ${v.filledCount()} ${fnv1a64(v.cells)}`);
  }
}

let pass = 0;
for (let i = 0; i < rustOut.length; i++) {
  const ok = rustOut[i] === jsLines[i];
  if (ok) pass++;
  console.log(`${ok ? "OK  " : "DIFF"} rust: ${rustOut[i]}`);
  if (!ok) console.log(`      js:   ${jsLines[i]}`);
}
console.log(`PARITY: ${pass}/${rustOut.length}`);
process.exit(pass === rustOut.length && rustOut.length === 15 ? 0 : 1);
