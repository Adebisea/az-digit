"""Export the site as static files into build/."""

from flask_frozen import Freezer

import config
import insights
from app import app

# Links are built from SITE_URL, so update it in config.py if the address changes.
app.config["FREEZER_BASE_URL"] = config.SITE_URL
freezer = Freezer(app)

@freezer.register_generator
def insight():  # noqa: F811
    for article in insights.load():
        yield {"slug": article["slug"]}


if __name__ == "__main__":
    freezer.freeze()
