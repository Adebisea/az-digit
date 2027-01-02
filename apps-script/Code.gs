/**
 * One form submission -> a row in this Google Sheet, an email and a WhatsApp alert.
 * Setup steps are in the README. Keys go in Script Properties, never in this file.
 *   NOTIFY_EMAIL     where enquiry emails go
 *   WHATSAPP_PHONE   your number with country code
 *   CALLMEBOT_APIKEY key sent to you by CallMeBot
 */
const FIELDS = ['name', 'reply_to', 'need', 'preferred_call_time', 'time_zone', 'message', 'organisation', 'consent'];
const HEADINGS = ['Received', 'Name', 'Contact', 'Need', 'Preferred call', 'Time zone', 'Message', 'Business', 'Consent'];

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p._honey) return reply(true); // bots fill the hidden field
  const d = {};
  FIELDS.forEach(function (f) { d[f] = String(p[f] || '').trim().slice(0, 2000); });
  if (!d.name || !d.reply_to || !d.message) return reply(false);

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    if (sheet.getLastRow() === 0) sheet.appendRow(HEADINGS);
    else sheet.getRange(1, 1, 1, HEADINGS.length).setValues([HEADINGS]); // adds new headings
    sheet.appendRow([new Date()].concat(FIELDS.map(function (f) { return asText(d[f]); })));
  } finally {
    lock.releaseLock();
  }

  // The row is saved. A failed alert must not tell the visitor to send again.
  attempt(function () { sendEmail(d); });
  attempt(function () { sendWhatsApp(d); });
  return reply(true);
}

// Stops a visitor's text from running as a spreadsheet formula.
function asText(value) {
  return /^[=+\-@]/.test(value) ? "'" + value : value;
}

function sendEmail(d) {
  const to = setting('NOTIFY_EMAIL');
  if (!to) return;
  const body = FIELDS.map(function (f, i) { return HEADINGS[i + 1] + ': ' + d[f]; }).join('\n');
  const options = { name: 'AZDIGIT website' };
  if (/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+$/.test(d.reply_to)) options.replyTo = d.reply_to;
  MailApp.sendEmail(to, 'New website enquiry: ' + d.need.slice(0, 60), body, options);
}

function sendWhatsApp(d) {
  const phone = setting('WHATSAPP_PHONE');
  const key = setting('CALLMEBOT_APIKEY');
  if (!phone || !key) return;
  // Kept short so little visitor data passes through the third-party service.
  const text = 'New enquiry from ' + d.name.slice(0, 60) + ' (' + d.need.slice(0, 40) + '). See the sheet.';
  const url = 'https://api.callmebot.com/whatsapp.php?phone=' + encodeURIComponent(phone) +
    '&text=' + encodeURIComponent(text) + '&apikey=' + encodeURIComponent(key);
  UrlFetchApp.fetch(url);
}

function setting(name) {
  return PropertiesService.getScriptProperties().getProperty(name);
}

function attempt(fn) {
  try { fn(); } catch (err) { console.error(err); }
}

function reply(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok }))
    .setMimeType(ContentService.MimeType.JSON);
}

// Run once from the editor to grant permissions and check all three arrive.
function testSubmission() {
  doPost({ parameter: { name: 'Test', reply_to: '+2340000000000', need: 'Both', message: 'Test enquiry' } });
}
