"""Export the site as static files into build/."""

from flask_frozen import Freezer

from app import app

app.config["FREEZER_RELATIVE_URLS"] = True  # works under /az-digit/ on GitHub Pages
freezer = Freezer(app)

if __name__ == "__main__":
    freezer.freeze()
