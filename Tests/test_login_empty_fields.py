from src.pages.login_page import LoginPage
from src.config.config import VALID_USERNAME,VALID_PASSWORD

def test_login_both_fields_empty(driver):
    page = LoginPage(driver)
    page.open()
    page.login("", "")

    assert page.get_error_message() == "Your username is invalid!"


# def test_login_username_empty(driver):
#     page = LoginPage(driver)
#     page.open()
#     page.login("", VALID_PASSWORD)

#     assert page.get_error_message() == "Your username is invalid!"


# def test_login_password_empty(driver):
#     page = LoginPage(driver)
#     page.open()
#     page.login(VALID_USERNAME, "")

#     assert page.get_error_message() == "Your password is invalid!"