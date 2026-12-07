// Build dist/: gộp CSS theo thứ tự layer, chép HTML/JS/ảnh, thay khối CSS:BEGIN/END bằng 1 link style.css.
import { readFileSync, writeFileSync, mkdirSync, cpSync, existsSync } from "node:fs";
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
  "object/project/_p-home.css", "object/project/_p-shop.css", "object/project/_p-pages.css",
  "object/utility/_u-utilities.css"
];
const css = cssFiles.map((f) => readFileSync(join(src, "css", f), "utf8")).join("\n");
mkdirSync(join(dist, "assets"), { recursive: true });
writeFileSync(join(dist, "assets", "style.css"), css);

for (const page of ["index.html", "shop.html", "san-pham.html", "lookbook.html", "ve-chung-toi.html", "lien-he.html", "ho-tro.html", "gio-hang.html"]) {
  let html = readFileSync(join(src, page), "utf8");
  html = html.replace(/<!-- CSS:BEGIN[\s\S]*?<!-- CSS:END -->/, '<link rel="stylesheet" href="assets/style.css">');
  html = html.replaceAll('src="assets/images/', 'src="assets/images/');
  writeFileSync(join(dist, page), html);
}
cpSync(join(src, "js"), join(dist, "js"), { recursive: true });
cpSync(join(src, "assets", "images"), join(dist, "assets", "images"), { recursive: true });
cpSync(join(src, "assets", "fonts"), join(dist, "assets", "fonts"), { recursive: true });
console.log("Built dist/: index.html, shop.html, assets/style.css (" + css.length + " bytes), js/, assets/images/");
if (!existsSync(join(dist, "index.html"))) process.exit(1);
