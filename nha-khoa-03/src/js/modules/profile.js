export function initProfile() {
  const dialog = document.querySelector(".js-profile");
  if (!dialog) return;
  const img = dialog.querySelector(".js-profile-img");
  const name = dialog.querySelector(".js-profile-name");
  const role = dialog.querySelector(".js-profile-role");
  const bio = dialog.querySelector(".js-profile-bio");

  document.querySelectorAll(".js-member-open").forEach((btn) => {
    btn.addEventListener("click", () => {
      const d = btn.dataset;
      img.src = d.img;
      img.alt = "Chân dung " + d.name;
      name.textContent = d.name;
      role.textContent = d.role;
      bio.innerHTML = d.bio.split("|").map((p) => `<p>${p}</p>`).join("");
      dialog.showModal();
    });
  });
  dialog.querySelector(".js-profile-close").addEventListener("click", () => dialog.close());
}
