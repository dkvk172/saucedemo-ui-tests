from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.title = page.locator(".title")
        self.item_img = page.locator(".inventory_item_img img").first

    def add_to_cart(self, item: str):
        self.page.locator(f"[data-test=\"add-to-cart-{item}\"]").click()

    def remove_from_cart(self, item: str):
        self.page.locator(f"[data-test=\"remove-{item}\"]").click()
