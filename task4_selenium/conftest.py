"""Browser fixtures for the Selenium UI tests."""
from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver

PRACTICE_URL = "https://rahulshettyacademy.com/AutomationPractice/"
SCREENSHOT_DIR = Path(__file__).parent / "screenshots"


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    drv = webdriver.Chrome(options=options)  # Selenium Manager finds the driver
    drv.get(PRACTICE_URL)
    yield drv
    drv.quit()


@pytest.fixture
def practice_page(driver):
    from .pages.practice_page import PracticePage
    return PracticePage(driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.funcargs:
        SCREENSHOT_DIR.mkdir(exist_ok=True)
        name = f"{item.name}_{datetime.now():%Y%m%d_%H%M%S}.png"
        item.funcargs["driver"].save_screenshot(str(SCREENSHOT_DIR / name))
