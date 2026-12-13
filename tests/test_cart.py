import re
import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui

def test_remove_item_from_cart(login_page, inventory_page, cart_page,page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_to_cart("sauce-labs-backpack")
    cart_page.open_cart()
    expect(page).to_have_url(re.compile(r".*/cart.html"))

    inventory_page.remove_from_cart("sauce-labs-backpack")

    expect(inventory_page.cart_badge).not_to_be_visible()

@pytest.mark.smoke
def test_checkout_cart(login_page, inventory_page, cart_page,page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_to_cart("sauce-labs-backpack")
    cart_page.open_cart()
    cart_page.start_checkout()
    expect(page).to_have_url(re.compile(r".*/checkout-step-one.html"))
    cart_page.fill_shopping("w","y","123")
    expect(page).to_have_url(re.compile(r".*/checkout-step-two.html"))
    cart_page.finish()
    expect(page).to_have_url(re.compile(r".*/checkout-complete.html"))

