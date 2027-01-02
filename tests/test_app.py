import pytest

import config
import insights
from app import app

PAGES = ["/", "/about/", "/services/", "/business-diagnostics/",
         "/insights/", "/contact/", "/privacy/", "/sitemap.xml", "/robots.txt", "/404.html"]


def page(path="/contact/"):
    return app.test_client().get(path).get_data(as_text=True)


@pytest.mark.parametrize("path", PAGES)
def test_page_loads(path):
    assert app.test_client().get(path).status_code == 200


def test_contact_links(monkeypatch):
    monkeypatch.setattr(config, "WHATSAPP_NUMBER", "+234 800 000 0000")
    monkeypatch.setattr(config, "EMAIL", "hello@example.com")
    html = page()
    for link in ("https://wa.me/2348000000000", "mailto:hello@example.com", "tel:+2348000000000"):
        assert link in html


def test_form_needs_consent():
    assert 'name="consent" value="Yes" required' in page()


def test_non_https_links_are_ignored(monkeypatch):
    monkeypatch.setattr(config, "FORM_ENDPOINT", "javascript:alert(1)")
    monkeypatch.setattr(config, "BOOKING_URL", "javascript:alert(2)")
    assert "javascript:alert" not in page()


def test_drafts_are_not_published(tmp_path):
    (tmp_path / "_draft.md").write_text("Title: Hidden")
    (tmp_path / "live.md").write_text("Title: Shown\n\nBody")
    assert [a["title"] for a in insights.load(tmp_path)] == ["Shown"]


def test_contact_page_has_confirmation_popup():
    html = page()
    assert 'id="toast"' in html and 'id="toast-close"' in html


def test_unknown_page_returns_404():
    assert app.test_client().get("/nope/").status_code == 404
