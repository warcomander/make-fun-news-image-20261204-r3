import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
if (!existsSync(src)) {
  console.error("entry.png is missing next to main.ts");
  process.exit(1);
}

const size = statSync(src).size;
if (size === 0 || size > MAX_BYTES) {
  console.error("entry.png size " + size + " is out of range (1..1048576)");
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
const copied = statSync(dst).size;
if (copied !== size) {
  console.error("copy incomplete: " + copied + " != " + size);
  process.exit(1);
}
console.log("copied entry.png (" + size + " bytes) to " + dst);
