import pytest
from playwright.sync_api import expect

pytestmark = [pytest.mark.ui, pytest.mark.negative]

@pytest.mark.parametrize(("username", "password", "message"), [
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
    ("", "", "Username is required"),
    ("standard_user", "wrong_password", "do not match any user"),
    ("STANDARD_USER", "secret_sauce", "do not match any user"),
],)
def test_login_reject(anonymous, login_page, username, password, message):
    login_page.open()
    login_page.login(username, password)
    expect(login_page.error).to_contain_text(message)