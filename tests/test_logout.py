import re
import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui

def test_logout_returns_to_login(authed_inventory, page, login_page):
    authed_inventory.logout()
    expect(page).to_have_url(re.compile(r".*/$"))
    expect(login_page.login_button).to_be_visible()

def test_after_logout_inventory_redirects(authed_inventory, page, inventory_page):
    authed_inventory.logout()
    inventory_page.open()
    expect(page).to_have_url(re.compile(r".*/$"))