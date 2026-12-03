// main.ts — news-image-20261203 entrypoint (Node 22, stdlib only).
// The entry is entry.png beside this file. The program checks the PNG
// (signature, IHDR dimensions, IEND tail, size caps) and copies it
// byte-for-byte to MAKEFUN_OUTPUT_DIR (default /output).
// Outside the grader: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const OUT = join(OUT_DIR, "entry.png");

const SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function fail(msg: string): never {
  throw new Error(`entry.png invalid: ${msg}`);
}

const buf = readFileSync(SRC);
if (buf.length < 33) fail("too short for a PNG");
if (!buf.subarray(0, 8).equals(SIG)) fail("bad PNG signature");
if (buf.toString("ascii", 12, 16) !== "IHDR") fail("first chunk is not IHDR");
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width < 1 || height < 1 || width > 1024 || height > 1024) {
  fail(`dimensions ${width}x${height} exceed 1024x1024`);
}
if (buf.length > 1048576) fail(`${buf.length} bytes exceeds 1 MiB`);
if (buf.toString("ascii", buf.length - 8, buf.length - 4) !== "IEND") {
  fail("missing IEND tail");
}
// Walk every chunk to the IEND so a truncated file cannot pass.
let pos = 8;
let sawIend = false;
while (pos + 8 <= buf.length) {
  const len = buf.readUInt32BE(pos);
  const type = buf.toString("ascii", pos + 4, pos + 8);
  if (pos + 12 + len > buf.length) fail(`chunk ${type} overruns the file`);
  if (type === "IEND") {
    sawIend = true;
    if (pos + 12 + len !== buf.length) fail("trailing bytes after IEND");
    break;
  }
  pos += 12 + len;
}
if (!sawIend) fail("no IEND chunk found");
const sha = createHash("sha256").update(buf).digest("hex");

mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(OUT, buf);
const back = readFileSync(OUT);
if (!back.equals(buf)) fail("output differs from entry.png");
console.log(`copied entry.png ${width}x${height} ${buf.length} bytes sha256 ${sha}`);
