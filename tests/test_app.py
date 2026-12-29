import config
from app import app


def page():
    return app.test_client().get("/").get_data(as_text=True)


def test_home_page_loads():
    assert config.BUSINESS_NAME in page()


def test_contact_links_appear_when_configured(monkeypatch):
    monkeypatch.setattr(config, "WHATSAPP_NUMBER", "+234 800 000 0000")
    monkeypatch.setattr(config, "EMAIL", "hello@example.com")
    html = page()
    assert "https://wa.me/2348000000000" in html
    assert "mailto:hello@example.com" in html
    assert "tel:+2348000000000" in html


def test_non_https_form_endpoint_is_ignored(monkeypatch):
    monkeypatch.setattr(config, "FORM_ENDPOINT", "javascript:alert(1)")
    assert "javascript:alert" not in page()


def test_form_posts_to_endpoint(monkeypatch):
    monkeypatch.setattr(config, "FORM_ENDPOINT", "https://script.google.com/macros/s/x/exec")
    assert 'action="https://script.google.com/macros/s/x/exec"' in page()
