from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

class BasePage:

    path: str = "/"

    def __init__(self, page: Page) -> None:
        self.page = page

    #---------------导航-----------------
    def open(self) -> BasePage:
        self.page.goto(self.path)
        return self

    #----------------元素----------------------
    def locator(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def click(self, selector: str) -> None:
        self.locator(selector).click()

    def fill(self, selector: str, value: str) -> None:
        self.locator(selector).fill(value)

    def text_of(self, selector: str) -> str:
        return self.locator(selector).inner_text()

    # ----------断言---------------
    def expect_visible(self, selector: str) -> None:
        expect(self.locator(selector)).to_be_visible()

    def expect_url(self, pattern) -> None:
        expect(self.page).to_have_url(pattern)