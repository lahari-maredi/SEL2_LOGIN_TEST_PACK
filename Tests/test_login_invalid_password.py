from src.pages.login_page import LoginPage
from src.utils.helpers import get_text

def test_login_invalid_password(driver):
    page = LoginPage(driver)
    page.open()
    page.login("student", "lahari")

    assert page.get_error_message() == "Your password is invalid!"