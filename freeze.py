"""Export the site as static files into build/."""

from flask_frozen import Freezer

import insights
from app import app

app.config["FREEZER_RELATIVE_URLS"] = True  # works under /az-digit/ on GitHub Pages
freezer = Freezer(app)

@freezer.register_generator
def insight():  # noqa: F811
    for article in insights.load():
        yield {"slug": article["slug"]}


if __name__ == "__main__":
    freezer.freeze()
