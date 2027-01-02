from datetime import date
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlparse

from flask import Flask, Response, abort, render_template
from markupsafe import Markup

import config
import content
import insights

app = Flask(__name__)


def https_or_empty(url: str) -> str:
    return url if urlparse(url).scheme == "https" else ""


def url_for_path(endpoint: str) -> str:
    return next(app.url_map.iter_rules(endpoint)).rule


def icon(name: str) -> Markup:
    """Put the SVG in the page itself, so it cannot fail to load."""
    return Markup((Path(app.static_folder) / "icons" / f"{name}.svg").read_text())


def asset_version() -> str:
    """Changes when the CSS or JS changes, so browsers fetch the new copy."""
    static = Path(app.static_folder)
    return sha256((static / "style.css").read_bytes() + (static / "main.js").read_bytes()).hexdigest()[:8]


app.jinja_env.globals["icon"] = icon


@app.context_processor
def shared():
    return {
        "name": config.BUSINESS_NAME,
        "version": asset_version(),
        "whatsapp": "".join(c for c in config.WHATSAPP_NUMBER if c.isdigit()),
        "email": config.EMAIL.strip(),
        "booking_url": https_or_empty(config.BOOKING_URL),
        "form_endpoint": https_or_empty(config.FORM_ENDPOINT),
        "analytics": config.GOATCOUNTER_CODE.strip(),
        "site_url": config.SITE_URL.rstrip("/"),
        "has_insights": bool(insights.load()),
        "year": date.today().year,
    }


@app.route("/")
def home():
    return render_template("home.html", services=content.SERVICES, challenges=content.CHALLENGES, founder=content.FOUNDER)


@app.route("/about/")
def about():
    return render_template("about.html", values=content.VALUES, founder=content.FOUNDER)


@app.route("/services/")
def services():
    return render_template("services.html", services=content.SERVICES, steps=content.STEPS)


@app.route("/business-diagnostics/")
def diagnostics():
    return render_template("diagnostics.html", assessed=content.ASSESSED)


@app.route("/insights/")
def insight_list():
    return render_template("insights.html", articles=insights.load())


@app.route("/insights/<slug>/")
def insight(slug):
    article = next((a for a in insights.load() if a["slug"] == slug), None)
    if article is None:
        abort(404)
    return render_template("insight.html", article=article)


@app.route("/contact/")
def contact():
    return render_template("contact.html", needs=content.NEEDS)


@app.route("/privacy/")
def privacy():
    return render_template("privacy.html")


@app.route("/404.html")
def not_found():
    return render_template("404.html")


@app.errorhandler(404)
def page_not_found(_error):
    return render_template("404.html"), 404


@app.route("/robots.txt")
def robots():
    return Response(f"User-agent: *\nAllow: /\nSitemap: {config.SITE_URL.rstrip('/')}/sitemap.xml\n", mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    pages = ["home", "about", "services", "diagnostics", "contact", "privacy"]
    paths = [url_for_path(p) for p in pages]
    if insights.load():
        paths += ["/insights/"] + [f"/insights/{a['slug']}/" for a in insights.load()]
    base = config.SITE_URL.rstrip("/")
    urls = "".join(f"<url><loc>{base}{p}</loc></url>" for p in paths)
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>'
    return Response(xml, mimetype="application/xml")


if __name__ == "__main__":
    app.run(debug=True)
