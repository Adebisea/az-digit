# az-digit

Website for AZDIGIT GROUP, a business transformation consultancy. Python (Flask), exported to static files.

## Edit your details
Contact details, booking link and analytics code are in `config.py`. Services, steps, founder profile
and other lists are in `content.py`. Articles are Markdown files in `content/insights/`. Headings and
paragraphs are in `templates/`. All can be edited on GitHub in the browser. See `docs/handover.md`.

## Run locally
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt pytest
    python app.py          # http://127.0.0.1:5000
    python -m pytest
    python freeze.py       # static site in build/

## Publish
In GitHub: Settings > Pages > Build and deployment > Source: **GitHub Actions**.
Every push to `main` then tests, builds and deploys the site.

## Enquiry form (Google Sheet, email, WhatsApp)
1. Create a Google Sheet. Open Extensions > Apps Script and paste in `apps-script/Code.gs`.
2. Project Settings > Script Properties: add `NOTIFY_EMAIL`, and for WhatsApp `WHATSAPP_PHONE` and `CALLMEBOT_APIKEY`.
3. In the editor, run `testSubmission` once and allow the permissions. Check the sheet and your inbox.
4. Deploy > New deployment > Web app. Execute as **Me**, who has access **Anyone**.
5. Paste the `/exec` URL into `FORM_ENDPOINT` in `config.py` and commit.

For Excel: File > Download > Microsoft Excel. After editing the script, deploy a new version.
WhatsApp key: see https://www.callmebot.com/blog/free-api-whatsapp-messages/ (personal use only).

After updating `Code.gs`: Deploy > Manage deployments > edit > Version: New version > Deploy. The URL stays the same.

`SITE_URL` in `config.py` is used to build every link. Change it in the same commit as any domain move.

## Publish to Hostinger (subdomain only)
The main site, azdigitgroup.com, is separate and must not be touched.
1. Create the subdomain in hPanel, then an FTP account limited to that subdomain's folder.
2. In GitHub add secrets `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD` and the variable
   `SITE_URL` (for example `https://it.azdigitgroup.com`).
3. Run Actions > Publish to Hostinger. The folder should be empty the first time.
