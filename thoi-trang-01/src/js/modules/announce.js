// Thanh thông báo: nút đóng, nhớ trạng thái trong phiên.
export function initAnnounce(root) {
  const bar = root.querySelector(".p-announce");
  if (!bar) return;
  if (sessionStorage.getItem("announce-closed") === "1") { bar.hidden = true; return; }
  bar.querySelector("[data-announce-close]")?.addEventListener("click", () => {
    bar.hidden = true;
    sessionStorage.setItem("announce-closed", "1");
  });
}
