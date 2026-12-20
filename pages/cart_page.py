from __future__ import annotations

from playwright.sync_api import Locator

from pages.base_page import BasePage

class CartPage(BasePage):
    path = "/cart.html"

    CART_LINK = '[data-test="shopping-cart-link"]'
    CHECKOUT = '[data-test="checkout"]'
    FIRSTNAME = '[data-test="firstName"]'
    LASTNAME = '[data-test="lastName"]'
    POSTALCODE = '[data-test="postalCode"]'
    CONTINUE = '[data-test="continue"]'
    FINISH = '[data-test="finish"]'
    CART_BADGE = ".shopping_cart_badge"

    @property
    def cart_badge(self) -> Locator:
        return self.locator(self.CART_BADGE)

    def open_cart(self) -> None:
        self.click(self.CART_LINK)

    def start_checkout(self) -> None:
        self.click(self.CHECKOUT)

    def fill_shopping(self, first: str, last: str, postal: str) -> None:
        self.fill(self.FIRSTNAME, first)
        self.fill(self.LASTNAME, last)
        self.fill(self.POSTALCODE, postal)
        self.click(self.CONTINUE)

    def remove_item(self, item: str) -> None:
        self.click(f'[data-test="remove-{item}"]')

    def finish(self) -> None:
        self.click(self.FINISH)