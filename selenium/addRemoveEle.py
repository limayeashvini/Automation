'''Scenario — Add and remove elements
Practice URL: https://the-internet.herokuapp.com/add_remove_elements/
1. Store the Add Element button as a locator tuple, e.g. ADD_BUTTON = (By.XPATH,
"//button[text()='Add Element']"), and use find_element(*ADD_BUTTON) (Selenium question 4).
2. Click Add Element 5 times in a loop.
3. Find all Delete buttons with find_elements(By.CLASS_NAME, "added-manually") and assert there are
4. Click Delete twice (find the buttons again before each click), then assert there are 3.
5. Delete the remaining buttons and assert that find_elements() returns an empty list — no exception
(Day 12).'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select

options = webdriver.ChromeOptions()
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False,
})
driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/add_remove_elements/")
wait = WebDriverWait(driver, 10)

#1. Store the Add Element button as a locator tuple and use find_element(*ADD_BUTTON)
# 2. Click Add Element 5 times in a loop.
button=(By.TAG_NAME,"button")
for i in range(5):
    driver.find_element(*button).click()

#3. Find all Delete buttons and assert there are
delEle=(By.XPATH,"//div[@id='elements']/button")
deleteButtons=driver.find_elements(*delEle)

assert len(deleteButtons)==5

#4. Click Delete twice (find the buttons again before each click), then assert there are 3.
for i in range(2):
    driver.find_elements(*delEle)[0].click()
assert len(deleteButtons)==5

#5. Delete the remaining buttons and assert that find_elements() returns an empty list — no exception
while driver.find_elements(*delEle):
    driver.find_elements(*delEle)[0].click()
assert driver.find_elements(*delEle)==[]




