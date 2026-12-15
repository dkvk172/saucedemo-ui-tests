from __future__ import annotations

import time
import json
from pathlib import Path

import pytest
from playwright.sync_api import Browser

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

STATE_DIR = Path(__file__).parent.parent / '.auth'
STATE_TTL = 5 * 60
CREDENTIALS = ("standard_user", "secret_sauce")

def _state_usable(path:Path) -> bool:
    if not path.exists():
        return False
    if time.time() - path.stat().st_mtime >= STATE_TTL:
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError, OSError):
        return False

    cookies = data.get("cookies") or []
    session = next((c for c in cookies if c.get("name") == "session-username"), None)
    if not session:
        return False
    expires = session.get("expires", -1)
    return expires == -1 or expires > time.time() + 60

@pytest.fixture(scope="session")
def auth_state(playwright, browser_name, base_url) -> str:

    state_file = STATE_DIR / f"{browser_name}.json"
    if _state_usable(state_file):
        return str(state_file)

    STATE_DIR.mkdir(parents=True, exist_ok=True)
    browser: Browser = getattr(playwright, browser_name).launch()
    try:
        context = browser.new_context(base_url=base_url)
        page = context.new_page()
        LoginPage(page).open().login(*CREDENTIALS)
        page.wait_for_url("**/inventory.html")
        context.storage_state(path=str(state_file))
    finally:
        browser.close()

    return str(state_file)

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, auth_state, browser_name):
    return {**browser_context_args,
            "storage_state": auth_state,
            "viewport":{"width": 1440, "height": 900},
            }

@pytest.fixture
def anonymous(page):
    page.context.clear_cookies()
    return page

@pytest.fixture
def authed_inventory(inventory_page, login_page, browser_name) -> InventoryPage:
    inventory_page.open()
    if "/inventory.html" not in inventory_page.page.url:
        login_page.open()
        login_page.login(*CREDENTIALS)
        inventory_page.page.wait_for_url("**/inventory.html")
        inventory_page.page.context.storage_state(path=str(STATE_DIR / f"{browser_name}.json"))
    inventory_page.expect_loaded()
    return inventory_page

@pytest.fixture()
def login_page(page):
    return LoginPage(page)

@pytest.fixture()
def inventory_page(page):
    return InventoryPage(page)

@pytest.fixture()
def cart_page(page):
    return CartPage(page)