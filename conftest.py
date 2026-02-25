import pytest
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from src.utils.driver_factory import get_driver
from src.utils.helpers import capture_screenshot


@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        if call.excinfo:
            if call.excinfo.errisinstance(
                (AssertionError, NoSuchElementException, TimeoutException)
            ):
                driver = item.funcargs.get("driver")
                if driver:
                    capture_screenshot(driver, item.name)