import pytest
from pages.Login_page import LoginPage
from pages.Inventory_page import InventoryPage
from pages.cart_page import CartPage

@pytest.fixture()
def login_page(page):
    return LoginPage(page)

@pytest.fixture()
def inventory_page(page):
    return InventoryPage(page)

@pytest.fixture()
def cart_page(page):
    return CartPage(page)