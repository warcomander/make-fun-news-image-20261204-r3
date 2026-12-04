// Courier for the news-image-20261204 round-3 front page.
//
// The page itself is the PNG sitting next to this file (entry.png, drawn by
// paint.py). This script does no drawing: it checks the PNG exists, is
// non-empty and fits the 1 MiB cap, then copies it byte-for-byte into the
// directory the harness points at with MAKEFUN_OUTPUT_DIR.
import { mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ONE_MIB = 1024 * 1024;
const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(here, "entry.png");

const targetDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!targetDir) {
  console.error("missing MAKEFUN_OUTPUT_DIR, cannot place entry.png");
  process.exit(1);
}

const info = statSync(sourcePath, { throwIfNoEntry: false });
if (!info || info.size < 1 || info.size > ONE_MIB) {
  console.error("entry.png has an unusable size: " + (info ? info.size : "absent"));
  process.exit(1);
}

const bytes = readFileSync(sourcePath);
mkdirSync(targetDir, { recursive: true });
const targetPath = join(targetDir, "entry.png");
writeFileSync(targetPath, bytes);
if (statSync(targetPath).size !== bytes.length) {
  console.error("entry.png was not copied whole");
  process.exit(1);
}
console.log("placed entry.png (" + bytes.length + " bytes) in " + targetDir);
