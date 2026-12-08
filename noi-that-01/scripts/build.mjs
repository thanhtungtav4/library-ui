import { cp, mkdir, readFile, writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { join } from "node:path";
const dir = fileURLToPath(new URL("../", import.meta.url));
const src = join(dir, "src");
const out = join(dir, "dist");
const pageInfo = [
  ["index", "Xưởng Nếp Mộc | Nội thất gỗ làm theo đặt riêng", "Khám phá mẫu website xưởng mộc: bếp, tủ đóng riêng, hồ sơ công trình và quy trình tư vấn.", "none"],
  ["du-an", "Công trình nội thất | Xưởng Nếp Mộc", "Tuyển tập ba ý tưởng nội thất: bếp nhà có nắng, căn hộ gỗ óc chó và tủ hiên xanh.", "projects"],
  ["nha-co-nang", "Bếp Nhà Có Nắng | Công trình mẫu Nếp Mộc", "Một gian bếp tưởng tượng lấy ánh sáng, gỗ sồi và mặt đá làm điểm tựa cho sinh hoạt mỗi ngày.", "projects"],
  ["tu-van", "Hẹn tư vấn nội thất | Xưởng Nếp Mộc", "Xem quy trình làm việc và thử form tư vấn trong mẫu website xưởng mộc. Không thu thông tin thật.", "contact"],
];
const shell = await readFile(join(src, "layout.html"), "utf8");
await mkdir(out, { recursive: true });
await cp(join(src, "assets"), join(out, "assets"), { recursive: true });
await cp(join(src, "js"), join(out, "js"), { recursive: true });
for (const [id, title, description, section] of pageInfo) {
  const content = await readFile(join(src, id + ".html"), "utf8");
  const page = shell.replace("{{title}}", title).replace("{{description}}", description)
    .replace("{{content}}", () => content)
    .replace("{{projects}}", section === "projects" ? ' aria-current="true"' : "")
    .replace("{{contact}}", section === "contact" ? ' aria-current="page"' : "");
  await writeFile(join(out, id + ".html"), page);
}
console.log("Built:", pageInfo.map(p => p[0] + ".html").join(", "));
