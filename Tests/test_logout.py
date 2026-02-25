from src.pages.login_page import LoginPage

def test_logout(driver):
    page = LoginPage(driver)
    page.open()
    page.login("student", "Password123")

    page.logout()

    assert "practice-test-login" in driver.current_url