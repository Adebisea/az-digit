"""Business details. Edit this file, commit, and the site redeploys."""
import os

BUSINESS_NAME = "AZDIGIT GROUP"

# Digits only, with country code and no "+", e.g. "2348012345678".
WHATSAPP_NUMBER = "447784166440"
# e.g. "hello@example.com"
EMAIL = "Azeez@Azdigitgroup.com"
# Paste your Google Apps Script web app URL (ends in /exec). See the README.
# Until then, the form opens WhatsApp with the message already written.
FORM_ENDPOINT = "https://script.google.com/macros/s/AKfycbxW6SATD-rRzkpjCYB1ceZeybchcA1_ZXatogooIBNcuxKxqzP-eo1Z0VKQltVjPyMQsA/exec"

# Google Calendar appointment page or similar (https). Empty: the form takes call requests.
BOOKING_URL = ""
# Public address of the site, used for search engines. Change when you buy a domain.
SITE_URL = os.environ.get("SITE_URL", "https://adebisea.github.io/az-digit")
# GoatCounter site code for cookie-free visitor statistics. Empty: no analytics.
GOATCOUNTER_CODE = ""
