// news-image-20261127 — program entrypoint.
//
// The artwork ships pre-rendered as entry.png next to this file (see
// build_poster.py for how it was drawn). This script validates the PNG
// (signature, end chunk, byte cap, dimension cap) and copies it to the
// output folder named by MAKEFUN_OUTPUT_DIR, falling back to the
// script's own folder. Node built-ins only; nothing is fetched.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_HEAD = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const PNG_TAIL = [0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44,
  0xae, 0x42, 0x60, 0x82];
const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

function fail(why: string): never {
  throw new Error("invalid entry.png: " + why);
}

function bytesMatch(buf: Buffer, at: number, want: number[]): boolean {
  return want.every((b, i) => buf[at + i] === b);
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const source = join(here, "entry.png");
  const png = readFileSync(source);

  if (png.length < 33) fail("shorter than a PNG header");
  if (!bytesMatch(png, 0, PNG_HEAD)) fail("missing PNG signature");
  if (!bytesMatch(png, png.length - PNG_TAIL.length, PNG_TAIL)) {
    fail("missing IEND trailer (truncated file?)");
  }
  if (png.length >= MAX_BYTES) {
    fail(png.length + " bytes exceeds the 1 MiB limit");
  }
  const width = png.readUInt32BE(16);
  const height = png.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    fail("dimensions " + width + "x" + height + " exceed 1024 per side");
  }

  const outDir = process.env.MAKEFUN_OUTPUT_DIR || here;
  mkdirSync(outDir, { recursive: true });
  copyFileSync(source, join(outDir, "entry.png"));
  console.log("entry.png " + width + "x" + height + ", " + png.length +
    " bytes -> " + outDir);
}

main();
