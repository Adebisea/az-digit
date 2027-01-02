document.documentElement.classList.add("js");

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
// No call times in the past.
const when = document.getElementById("call");
const now = new Date();
when.min = new Date(now - now.getTimezoneOffset() * 60000).toISOString().slice(0, 16);

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const endpoint = form.getAttribute("action");
  if (endpoint) {
    button.disabled = true;
    toast.hidden = true;
    button.textContent = "Sending...";
    try {
      const response = await fetch(endpoint, { method: "POST", body: new URLSearchParams(new FormData(form)), signal: AbortSignal.timeout(30000) });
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
