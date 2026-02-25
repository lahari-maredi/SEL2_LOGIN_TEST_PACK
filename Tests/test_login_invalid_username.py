
from src.pages.login_page import LoginPage
from src.utils.helpers import get_text

def test_login_invalid_username(driver):
    page = LoginPage(driver)
    page.open()
    page.login("lahari", "Password123")

    
    assert page.get_error_message() == "Your username is invalid!"