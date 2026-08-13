from playwright.sync_api import Page

from app.core.constants import DASHBOARD_PATH, LOGIN_PATH
from app.dms.locators import login


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, base_url: str) -> None:
        url = f"{base_url}{LOGIN_PATH}"
        self.page.goto(url, wait_until="domcontentloaded")

    def enter_username(self, username: str) -> None:
        self.page.locator(login.USERNAME).fill(username)

    def enter_password(self, password: str) -> None:
        self.page.locator(login.PASSWORD).fill(password)

    def submit(self) -> None:
        self.page.locator(login.SUBMIT).click()

    def wait_for_dashboard(self) -> None:
        self.page.wait_for_url(
            f"**{DASHBOARD_PATH}",
            wait_until="domcontentloaded",
        )

    def is_logged_in(self) -> bool:
        return DASHBOARD_PATH in self.page.url

    def login(self, username: str, password: str) -> None:
        self.enter_username(username)
        self.enter_password(password)
        self.submit()
        self.wait_for_dashboard()