from __future__ import annotations
from playwright.sync_api import Locator, expect
from pages.base_page import BasePage

class LoginPage(BasePage):
    path = "/"

    USERNAME = '[data-test="username"]'
    PASSWORD = '[data-test="password"]'
    LOGIN_BUTTON = '[data-test="login-button"]'
    ERROR = '[data-test="error"]'

    @property
    def username(self) -> Locator:
        return self.locator(self.USERNAME)

    @property
    def password(self) -> Locator:
        return self.locator(self.PASSWORD)

    @property
    def error(self) -> Locator:
        return self.locator(self.ERROR)

    @property
    def login_button(self) -> Locator:
        return self.locator(self.LOGIN_BUTTON)

    def login(self, user: str, password: str) -> None:
        self.username.fill(user)
        self.password.fill(password)
        self.click(self.LOGIN_BUTTON)

    def login_as_standard_user(self) -> None:
        self.login("standard_user", "secret_sauce")
