// Front page: Sunday 6 December 2026 in one image.
//
// This program writes the entry image to the output directory.
// The image itself is drawn by draw.py and stored in this repo as
// entry.png. This program does no drawing and no network access:
// it only copies that one file to /output/entry.png.
//
// Run with Node 22:
//   node main.ts
// The output directory can be overridden with MAKEFUN_OUTPUT_DIR.

import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outputDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`entry.png not found next to main.ts: ${source}`);
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, destination);

console.log(`Wrote ${destination}`);
