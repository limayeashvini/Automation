'''Scenario — Data-driven login test with parametrize
Practice URL: https://the-internet.herokuapp.com/login
1. Write one pytest test function test_login(driver, username, password, expected) with a driver fixture
that opens Chrome and quits it after the test.
2. Add @pytest.mark.parametrize with three cases in a list: tomsmith / SuperSecretPassword! / You
logged into a secure area!; wronguser / SuperSecretPassword! / Your username is invalid!; tomsmith /
wrongpass / Your password is invalid!
3. In the test, enter the username and password, click Login, and read the message (id flash) with .text.
4. Assert the message contains the expected text.
5. Run pytest -v and confirm 3 tests run and pass.'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import pytest

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False,
    })
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.implicitly_wait(3)
    print(driver.title)
    yield driver
    driver.quit()

#1. Write one pytest test function test_login(driver, username, password, expected) with a driver fixture
#that opens Chrome and quits it after the test.

@pytest.mark.parametrize("username, password, expected", [
    ("tomsmith",  "SuperSecretPassword!", "You logged into a secure area!"),
    ("wronguser", "SuperSecretPassword!", "Your username is invalid!"),
    ("tomsmith",  "wrongpass",            "Your password is invalid!"),
])
def test_login(driver, username, password, expected):
    driver.get("https://the-internet.herokuapp.com/login")
    driver.find_element(By.ID,"username").send_keys(username)
    driver.find_element(By.ID,"password").send_keys(password)
    driver.find_element(By.TAG_NAME,"button").click()
    msg=driver.find_element(By.ID,"flash").text
    assert expected in msg





