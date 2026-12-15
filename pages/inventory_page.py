from __future__ import annotations

from playwright.sync_api import Locator, expect

from pages.base_page import BasePage

class InventoryPage(BasePage):
    path = "/inventory.html"

    TITLE = ".title"
    CART_BADGE = ".shopping_cart_badge"
    ITEM_IMG = ".inventory_item_img img"

    SORT = '[data-test="product-sort-container"]'
    ITEM_NAMES = ".inventory_item_name"
    ITEM_PRICES = ".inventory_item_price"
    MENU = "#react-burger-menu-btn"
    LOGOUT = '[data-test="logout-sidebar-link"]'

    @property
    def title(self) -> Locator:
        return self.locator(self.TITLE)

    @property
    def cart_badge(self) -> Locator:
        return self.locator(self.CART_BADGE)

    @property
    def item_img(self) -> Locator:
        return self.locator(self.ITEM_IMG).first

    @property
    def item_names_locator(self) -> Locator:
        return self.locator(self.ITEM_NAMES)

    @property
    def item_prices_locator(self) -> Locator:
        return self.locator(self.ITEM_PRICES)

    def add_to_cart(self, item: str) -> None:
        self.click(f'[data-test=\"add-to-cart-{item}\"]')

    def remove_from_cart(self, item: str) -> None:
        self.click(f'[data-test=\"remove-{item}\"]')

    def expect_loaded(self) -> None:
        expect(self.title).to_have_text("Products")

    def item_names(self) -> list[str]:
        return [t.strip() for t in self.item_names_locator.all_inner_texts()]

    def item_prices(self) -> list[float]:
        return [
            float(t.replace("$", "").replace(",", ""))
            for t in self.item_prices_locator.all_inner_texts()
        ]

    def sort_by(self, value:str) -> None:
        self.page.locator(self.SORT).select_option(value)

    def logout(self) -> None:
        self.click(self.MENU)
        self.click(self.LOGOUT)
