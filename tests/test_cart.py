import re
import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui

def test_remove_item_from_cart(authed_inventory, inventory_page, cart_page,page):
    authed_inventory.add_to_cart("sauce-labs-backpack")
    cart_page.open_cart()
    expect(page).to_have_url(re.compile(r".*/cart.html"))
    cart_page.remove_item("sauce-labs-backpack")
    expect(inventory_page.cart_badge).not_to_be_visible()

@pytest.mark.smoke
def test_checkout_cart(authed_inventory, inventory_page, cart_page,page):
    authed_inventory.add_to_cart("sauce-labs-backpack")
    cart_page.open_cart()
    cart_page.start_checkout()
    expect(page).to_have_url(re.compile(r".*/checkout-step-one.html"))
    cart_page.fill_shopping("w","y","123")
    expect(page).to_have_url(re.compile(r".*/checkout-step-two.html"))
    cart_page.finish()
    expect(page).to_have_url(re.compile(r".*/checkout-complete.html"))
    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")

