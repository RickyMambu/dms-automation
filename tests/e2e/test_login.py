from playwright.sync_api import sync_playwright

from app.core.config import get_settings
from app.dms.client.browser import BrowserManager
from app.dms.pages.login_page import LoginPage


def main():
    settings = get_settings()

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False,
        )

        browser_manager = BrowserManager(browser)
        page = browser_manager.start()

        try:
            login_page = LoginPage(page)

            print("Opening DMS login page...")
            login_page.open(settings.dms_url)

            print("Logging in...")
            login_page.login(
                settings.dms_username,
                settings.dms_password,
            )

            if login_page.is_logged_in():
                print("LOGIN SUCCESS")
                print(f"Current URL: {page.url}")
            else:
                print("LOGIN FAILED")

        finally:
            browser_manager.close()
            browser.close()


if __name__ == "__main__":
    main()