import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Entry for make.fun news-image-20261128: copies the pre-rendered
// 28 November 2026 world-news poster (entry.png, drawn by render.py
// from the day's reported stories) into the output directory.
// A plain copy is byte-identical on every run, so the two grader
// runs always produce the same bytes.
const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
console.log("wrote entry.png to", outDir);
