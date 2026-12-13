import re
import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui

#def test_login_performance_glitch_user(login_page,inventory_page, page):
#    login_page.open()
#    login_page.login("performance_glitch_user", "secret_sauce")

#    expect(page).to_have_url(re.compile(r".*/inventory.html"))
#    expect(inventory_page.title).to_have_text("Products")


def test_has_title(login_page, page):
    login_page.open()

    expect(page).to_have_title(re.compile("Swag Labs"))

def test_add_to_cart(login_page,inventory_page):
    login_page.open()
    login_page.login_as_standard_user()
    inventory_page.add_to_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_text("1")

def test_add_two_items(login_page, inventory_page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.add_to_cart("sauce-labs-bike-light")
    expect(inventory_page.cart_badge).to_have_text("2")

def test_remove_from_cart(login_page,inventory_page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_to_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_text("1")
    inventory_page.remove_from_cart("sauce-labs-backpack")

    expect(inventory_page.cart_badge).not_to_be_visible()

def test_remove_one_from_cart(login_page,inventory_page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.add_to_cart("sauce-labs-bike-light")
    expect(inventory_page.cart_badge).to_have_text("2")
    inventory_page.remove_from_cart("sauce-labs-backpack")

    expect(inventory_page.cart_badge).to_have_text("1")


def test_remove_all_from_cart(login_page,inventory_page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.add_to_cart("sauce-labs-bike-light")
    expect(inventory_page.cart_badge).to_have_text("2")
    inventory_page.remove_from_cart("sauce-labs-backpack")
    inventory_page.remove_from_cart("sauce-labs-bike-light")

    expect(inventory_page.cart_badge).not_to_be_visible()
