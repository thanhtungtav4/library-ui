export function initContact() {
  const form = document.querySelector(".js-contact-form");
  if (!form) return;
  const send = form.querySelector(".js-send");
  const validate = () => {
    send.disabled = !form.checkValidity();
  };
  form.addEventListener("input", validate);
  form.addEventListener("change", validate);
  validate();
}
