from __future__ import annotations

from playwright.sync_api import Locator, expect

from pages.base_page import BasePage

class InventoryPage(BasePage):
    path = "/inventory.html"

    TITLE = ".title"
    CART_BADGE = ".shopping_cart_badge"
    ITEM_IMG = ".inventory_item_img img"

    @property
    def title(self) -> Locator:
        return self.locator(self.TITLE)

    @property
    def cart_badge(self) -> Locator:
        return self.locator(self.CART_BADGE)

    @property
    def item_img(self) -> Locator:
        return self.locator(self.ITEM_IMG).first

    def add_to_cart(self, item: str) -> None:
        self.click(f'[data-test=\"add-to-cart-{item}\"]')

    def remove_from_cart(self, item: str) -> None:
        self.click(f'[data-test=\"remove-{item}\"]')

    def expect_loaded(self) -> None:
        expect(self.title).to_have_text("Products")
