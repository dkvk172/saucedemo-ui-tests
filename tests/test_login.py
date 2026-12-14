import re
import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui

@pytest.mark.smoke
def test_login_success(anonymous, login_page,inventory_page, page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile(r".*/inventory.html"))
    expect(inventory_page.title).to_have_text("Products")


def test_login_wrong_username(anonymous, login_page):
    login_page.open()
    login_page.login("wrong_user", "secret_sauce")
    expect(login_page.error).to_contain_text("do not match any user")

def test_login_locked_out_username(anonymous,login_page):
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    expect(login_page.error).to_contain_text("locked out")

def test_login_problem_username(anonymous, login_page, inventory_page, page):
    login_page.open()
    login_page.login("problem_user", "secret_sauce")
    expect(page).to_have_url(re.compile(r".*/inventory.html"))
    expect(inventory_page.item_img).to_have_attribute("src", re.compile("sl-404"))
