# az-digit

Website for Az-digit: business websites and workflow automation. Python (Flask), exported to static files.

## Edit your details
Contact details and credentials are in `config.py`. Example automations are in `content.py`.

## Run locally
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt pytest
    python app.py          # http://127.0.0.1:5000
    python -m pytest
    python freeze.py       # static site in build/

## Publish
In GitHub: Settings > Pages > Build and deployment > Source: **GitHub Actions**.
Every push to `main` then tests, builds and deploys the site.
