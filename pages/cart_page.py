from playwright.sync_api import Page

class CartPage():
    def __init__(self, page: Page):
        self.page = page
        self.cart_link = page.locator("[data-test=\"shopping-cart-link\"]")
        self.checkout_button =page.locator("[data-test=\"checkout\"]")
        self.firstname = page.locator("[data-test=\"firstName\"]")
        self.lastname = page.locator("[data-test=\"lastName\"]")
        self.postalcode = page.locator("[data-test=\"postalCode\"]")
        self.continue_button = page.locator("[data-test=\"continue\"]")
        self.finish_button = page.locator("[data-test=\"finish\"]")
        self.back_to_products = page.locator("[data-test=\"back-to-products\"]")

    def checkout(self, first, last, postal):
        self.firstname.fill(first)
        self.lastname.fill(last)
        self.postalcode.fill(postal)
        self.continue_button.click()
