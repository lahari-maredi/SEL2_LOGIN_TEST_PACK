import os
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

SCREENSHOT_DIR = "reports/screenshots"


def ensure_screenshot_folder():
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)


def click(driver, locator):
    driver.find_element(*locator).click()


def type_text(driver, locator, text):
    element = driver.find_element(*locator)
    element.clear()
    element.send_keys(text)


def wait_for_element(driver, locator, timeout=10):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )


def get_text(driver, locator):
    return driver.find_element(*locator).text


def capture_screenshot(driver, name):
    ensure_screenshot_folder()
    timestamp = int(time.time())
    driver.save_screenshot(f"{SCREENSHOT_DIR}/{name}_{timestamp}.png")