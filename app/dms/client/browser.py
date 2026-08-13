from playwright.sync_api import Browser, BrowserContext, Page


class BrowserManager:
    def __init__(self, browser: Browser):
        self.browser = browser
        self.context: BrowserContext | None = None
        self.page: Page | None = None

    def start(self) -> Page:
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

        return self.page

    def close(self) -> None:
        if self.context:
            self.context.close()
            self.context = None
            self.page = None