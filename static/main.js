document.documentElement.classList.add("js");

const tabs = document.querySelectorAll("[data-task]");
const panels = document.querySelectorAll("[data-panel]");

function show(id) {
  tabs.forEach((t) => t.setAttribute("aria-pressed", String(t.dataset.task === id)));
  panels.forEach((p) => (p.hidden = p.dataset.panel !== id));
}
tabs.forEach((t) => t.addEventListener("click", () => show(t.dataset.task)));
if (tabs.length) show(tabs[0].dataset.task);

// One button. With an endpoint, the script behind it delivers everywhere.
// Without one, the message opens in WhatsApp (or email).
const form = document.getElementById("enquiry");
if (form) setUpForm();

function setUpForm() {
const toast = document.getElementById("toast");
const toastText = document.getElementById("toast-text");
document.getElementById("toast-close").addEventListener("click", () => (toast.hidden = true));
function notify(message) {
  toastText.textContent = message;
  toast.hidden = false;
}
const button = form.querySelector("button");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const endpoint = form.getAttribute("action");
  if (endpoint) {
    button.disabled = true;
    toast.hidden = true;
    button.textContent = "Sending...";
    try {
      const response = await fetch(endpoint, { method: "POST", body: new URLSearchParams(new FormData(form)) });
      if (!(await response.json()).ok) throw new Error("rejected");
      form.reset();
      notify("Sent. We'll get in touch soon.");
    } catch {
      notify("We could not confirm that was sent. Please message us on WhatsApp or email.");
    }
    button.disabled = false;
    button.textContent = "Send enquiry";
    return;
  }
  const data = new FormData(form);
  const text = `Name: ${data.get("name")}\nContact: ${data.get("reply_to")}\nBusiness: ${data.get("organisation") || "not given"}\nNeed: ${data.get("need")}\nPreferred call: ${data.get("preferred_call_time").replace("T", " ") || "not given"} ${data.get("time_zone")}\n\n${data.get("message")}`;
  if (form.dataset.whatsapp) {
    window.location.href = `https://wa.me/${form.dataset.whatsapp}?text=${encodeURIComponent(text)}`;
  } else if (form.dataset.email) {
    window.location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent("Website enquiry")}&body=${encodeURIComponent(text)}`;
  }
});
}

// "?need=diagnostic" on a link preselects that option.
const wanted = new URLSearchParams(window.location.search).get("need");
const option = [...document.querySelectorAll("#need option")].find((o) => o.dataset.key === wanted);
if (option) option.selected = true;
