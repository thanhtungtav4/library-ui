// Build dist/: gộp CSS theo thứ tự layer, chép HTML/JS/ảnh/font, thay khối CSS:BEGIN/END bằng 1 link style.css.
import { readFileSync, writeFileSync, mkdirSync, cpSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const src = join(root, "src");
const dist = join(root, "dist");

const cssFiles = [
  "foundation/_order.css", "foundation/_reset.css", "foundation/_tokens.css",
  "foundation/_fonts.css", "foundation/_base.css",
  "layout/_l-header.css", "layout/_l-footer.css",
  "object/component/_c-components.css",
  "object/project/_p-home.css", "object/project/_p-pages.css",
  "object/utility/_u-utilities.css"
];
const css = cssFiles.map((f) => readFileSync(join(src, "css", f), "utf8")).join("\n");
mkdirSync(join(dist, "assets"), { recursive: true });
writeFileSync(join(dist, "assets", "style.css"), css);

const pages = ["index.html", "dich-vu.html", "dich-vu-chi-tiet.html", "nu-cuoi.html",
  "ca-nu-cuoi.html", "ve-chung-toi.html", "dat-lich.html", "ho-tro.html"];
for (const page of pages) {
  let html = readFileSync(join(src, page), "utf8");
  html = html.replace(/<!-- CSS:BEGIN[\s\S]*?<!-- CSS:END -->/, '<link rel="stylesheet" href="assets/style.css">');
  writeFileSync(join(dist, page), html);
}
cpSync(join(src, "js"), join(dist, "js"), { recursive: true });
cpSync(join(src, "assets", "images"), join(dist, "assets", "images"), { recursive: true });
cpSync(join(src, "assets", "fonts"), join(dist, "assets", "fonts"), { recursive: true });
console.log("Built dist/:", pages.join(", "), `| style.css ${css.length} bytes`);
