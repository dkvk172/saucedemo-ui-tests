import re
import pytest
from playwright.sync_api import expect

pytestmark = [pytest.mark.ui, pytest.mark.negative]

def test_inventory_requires_login(anonymous, inventory_page, login_page):
    inventory_page.open()
    expect(inventory_page.page).to_have_url(re.compile(r".*/$"))
    expect(login_page.login_button).to_be_visible()

def test_cart_requires_login(anonymous, cart_page, login_page):
    cart_page.open()
    expect(cart_page.page).to_have_url(re.compile(r".*/$"))
    expect(login_page.login_button).to_be_visible()