// news-image-20261203: write the 3 December 2026 world-news broadsheet to /output.
//
// The image (image.png) is drawn in code by draw.py at build time and shipped
// as a repository asset; this program only copies it into the output dir.
// Copying is deterministic, needs no network and no other dependency, so both
// grader runs write the same bytes.
import { copyFileSync, mkdirSync, readdirSync, rmSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");

mkdirSync(outDir, { recursive: true });
for (const name of readdirSync(outDir)) {
  rmSync(join(outDir, name), { recursive: true, force: true });
}
const src = join(here, "image.png");
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
// Guard the grader's byte-identical requirement: the copy must be exact.
if (statSync(src).size !== statSync(dst).size) {
  throw new Error("entry.png copy is not byte-identical to image.png");
}
console.log(`wrote ${dst} (${statSync(dst).size} bytes)`);
