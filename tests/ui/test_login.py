from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage


def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        login_page = LoginPage(page)
        login_page.load()
        login_page.login("standard_user", "secret_sauce")

        assert "inventory.html" in page.url
        browser.close()


def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        login_page = LoginPage(page)
        login_page.load()
        login_page.login("standard_user", "wrong_password")

        assert login_page.error_message.is_visible()
        browser.close()