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
const note = document.getElementById("status");
const button = form.querySelector("button");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const endpoint = form.getAttribute("action");
  if (endpoint) {
    button.disabled = true;
    note.textContent = "Sending...";
    try {
      const response = await fetch(endpoint, { method: "POST", body: new URLSearchParams(new FormData(form)) });
      if (!(await response.json()).ok) throw new Error("rejected");
      form.reset();
      note.textContent = "Sent. We will be in touch.";
    } catch {
      note.textContent = "We could not confirm that was sent. Please message us on WhatsApp or email.";
    }
    button.disabled = false;
    return;
  }
  const data = new FormData(form);
  const text = `Name: ${data.get("name")}\nContact: ${data.get("reply_to")}\nNeed: ${data.get("need")}\nPreferred call: ${data.get("preferred_call_time").replace("T", " ") || "not given"} ${data.get("time_zone")}\n\n${data.get("message")}`;
  if (form.dataset.whatsapp) {
    window.location.href = `https://wa.me/${form.dataset.whatsapp}?text=${encodeURIComponent(text)}`;
  } else if (form.dataset.email) {
    window.location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent("Website enquiry")}&body=${encodeURIComponent(text)}`;
  }
});
