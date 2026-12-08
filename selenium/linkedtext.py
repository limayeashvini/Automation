'''Scenario — Navigate using link text
Practice URL: https://the-internet.herokuapp.com/
1. Open the home page. Find all links with find_elements(By.TAG_NAME, "a") and print the count (Day
11).
2. Click the link with By.LINK_TEXT "Form Authentication" and assert the URL contains /login.
3. Go back with driver.back() and assert you are on the home page again.
4. Click a link with By.PARTIAL_LINK_TEXT "Dropdown" and assert the page heading (h3) is Dropdown
List.
5. Print the heading's HTML with get_attribute("outerHTML")'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoAlertPresentException

options = webdriver.ChromeOptions()
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False,
})
driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/")
wait = WebDriverWait(driver, 10)

#1. Open the home page. Find all links with find_elements(By.TAG_NAME, "a") and print the count

links=driver.find_elements(By.TAG_NAME,"a")
print(f"number of links on page are {len(links)}")

#2. Click the link with By.LINK_TEXT "Form Authentication" and assert the URL contains /login.
driver.find_element(By.LINK_TEXT,"Form Authentication").click()
wait.until(EC.url_contains("/login"))
assert "/login" in driver.current_url
print(driver.current_url)

#3. Go back with driver.back() and assert you are on the home page again.
driver.back()
wait.until(EC.url_to_be("https://the-internet.herokuapp.com/"))
assert driver.current_url == "https://the-internet.herokuapp.com/"

#4.Click a link By.PARTIAL_LINK_TEXT "Dropdown" and assert the page heading (h3) is Dropdown List
driver.find_element(By.PARTIAL_LINK_TEXT,"Dropdown").click()
heading=wait.until(EC.visibility_of_element_located((By.TAG_NAME,"h3")))
assert heading.text == "Custom Dropdown"





