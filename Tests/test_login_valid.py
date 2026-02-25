from src.pages.login_page import LoginPage

def test_login_valid(driver):
    page = LoginPage(driver)
    page.open()
    page.login("student", "Password123")

    assert "logged-in-successfully" in driver.current_url