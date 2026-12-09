import { readFileSync, writeFileSync, mkdirSync, cpSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const src = join(root, "src");
const dist = join(root, "dist");

const CSS_FILES = [
  "css/foundation/_order.css",
  "css/foundation/_tokens.css",
  "css/foundation/_reset.css",
  "css/foundation/_fonts.css",
  "css/foundation/_base.css",
  "css/layout/_l-header.css",
  "css/layout/_l-footer.css",
  "css/object/component/_c-components.css",
  "css/object/project/_p-home.css",
  "css/object/project/_p-pages.css",
  "css/object/utility/_u-utilities.css",
];

const css = CSS_FILES.map((f) => readFileSync(join(src, f), "utf8").trim()).join("\n\n") + "\n";
mkdirSync(join(dist, "assets"), { recursive: true });
writeFileSync(join(dist, "assets/style.css"), css);

const link = '<link rel="stylesheet" href="assets/style.css">';
for (const page of ["index.html", "danh-muc.html", "danh-sach.html", "san-pham.html", "dai-ly.html", "tin-tuc.html", "gioi-thieu.html", "lien-he.html", "lua-chon.html"]) {
  const html = readFileSync(join(src, page), "utf8");
  writeFileSync(join(dist, page), html.replace(/<!-- CSS:BEGIN -->[\s\S]*?<!-- CSS:END -->/, link));
}
cpSync(join(src, "js"), join(dist, "assets/js"), { recursive: true });
for (const dir of ["images", "fonts", "icons"]) {
  const from = join(src, "assets", dir);
  if (existsSync(from)) cpSync(from, join(dist, "assets", dir), { recursive: true });
}
console.log("built dist/", css.length, "bytes css");
