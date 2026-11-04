from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator("[data-test=\"username\"]")
        self.password = page.locator("[data-test=\"password\"]")
        self.button = page.locator("[data-test=\"login-button\"]")
        self.error = page.locator("[data-test=\"error\"]")

    def login(self, user: str, pwd: str):
        self.username.fill(user)
        self.password.fill(pwd)
        self.button.click()

    def open(self):
        self.page.goto("https://www.saucedemo.com/")
