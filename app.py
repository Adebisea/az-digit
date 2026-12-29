from datetime import date
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlparse

from flask import Flask, render_template
from markupsafe import Markup

import config
from content import EXAMPLES

app = Flask(__name__)


def https_or_empty(url: str) -> str:
    return url if urlparse(url).scheme == "https" else ""


def icon(name: str) -> Markup:
    """Put the SVG in the page itself, so it cannot fail to load."""
    return Markup((Path(app.static_folder) / "icons" / f"{name}.svg").read_text())


def asset_version() -> str:
    """Changes when the CSS or JS changes, so browsers fetch the new copy."""
    static = Path(app.static_folder)
    return sha256((static / "style.css").read_bytes() + (static / "main.js").read_bytes()).hexdigest()[:8]


app.jinja_env.globals["icon"] = icon


@app.route("/")
def index():
    return render_template(
        "index.html",
        name=config.BUSINESS_NAME,
        version=asset_version(),
        whatsapp="".join(c for c in config.WHATSAPP_NUMBER if c.isdigit()),
        email=config.EMAIL.strip(),
        booking_url=https_or_empty(config.BOOKING_URL),
        form_endpoint=https_or_empty(config.FORM_ENDPOINT),
        examples=EXAMPLES,
        year=date.today().year,
    )


if __name__ == "__main__":
    app.run(debug=True)
