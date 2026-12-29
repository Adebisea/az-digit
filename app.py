from datetime import date
from urllib.parse import urlparse

from flask import Flask, render_template

import config
from content import EXAMPLES

app = Flask(__name__)


def https_or_empty(url: str) -> str:
    return url if urlparse(url).scheme == "https" else ""


@app.route("/")
def index():
    return render_template(
        "index.html",
        name=config.BUSINESS_NAME,
        whatsapp="".join(c for c in config.WHATSAPP_NUMBER if c.isdigit()),
        email=config.EMAIL.strip(),
        booking_url=https_or_empty(config.BOOKING_URL),
        form_endpoint=https_or_empty(config.FORM_ENDPOINT),
        credentials=config.CREDENTIALS,
        examples=EXAMPLES,
        year=date.today().year,
    )


if __name__ == "__main__":
    app.run(debug=True)
