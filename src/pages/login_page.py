from selenium.webdriver.common.by import By
from src.utils.helpers import click, type_text, wait_for_element


class LoginPage:

    URL = "https://practicetestautomation.com/practice-test-login/"

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "submit")
    ERROR_MSG = (By.ID, "error")
    LOGOUT_BTN = (By.LINK_TEXT, "Log out")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        type_text(self.driver, self.USERNAME, username)
        type_text(self.driver, self.PASSWORD, password)
        click(self.driver, self.LOGIN_BTN)

    def get_error_message(self):
        return wait_for_element(self.driver, self.ERROR_MSG).text

    def logout(self):
        click(self.driver, self.LOGOUT_BTN)