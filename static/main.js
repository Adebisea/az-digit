document.documentElement.classList.add("js");

const tabs = document.querySelectorAll("[data-task]");
const panels = document.querySelectorAll("[data-panel]");

function show(id) {
  tabs.forEach((t) => t.setAttribute("aria-pressed", String(t.dataset.task === id)));
  panels.forEach((p) => (p.hidden = p.dataset.panel !== id));
}
tabs.forEach((t) => t.addEventListener("click", () => show(t.dataset.task)));
if (tabs.length) show(tabs[0].dataset.task);

// Without a form service, hand the message to WhatsApp or the email app.
const form = document.getElementById("enquiry");
form.addEventListener("submit", (event) => {
  if (form.getAttribute("action") && event.submitter?.value !== "whatsapp") return;
  event.preventDefault();
  const data = new FormData(form);
  const text = `Name: ${data.get("name")}\nContact: ${data.get("reply_to")}\nNeed: ${data.get("need")}\nPreferred call: ${data.get("preferred_call_time").replace("T", " ") || "not given"} ${data.get("time_zone")}\n\n${data.get("message")}`;
  const channel = event.submitter?.value || (form.dataset.whatsapp ? "whatsapp" : "email");
  if (channel === "whatsapp" && form.dataset.whatsapp) {
    window.location.href = `https://wa.me/${form.dataset.whatsapp}?text=${encodeURIComponent(text)}`;
  } else if (form.dataset.email) {
    window.location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent("Website enquiry")}&body=${encodeURIComponent(text)}`;
  }
});
