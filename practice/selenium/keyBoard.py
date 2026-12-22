'''Scenario — Press keyboard keys
Practice URL: https://the-internet.herokuapp.com/key_presses
1. Scenario: A user presses keys in an input box and the page shows which key was pressed. Open the
page and print the heading.
2. Locate the input box using By.ID (id target).
3. Send Keys.ENTER and verify the result text (id result) says: You entered: ENTER
4. Send the letter A and verify the result says: You entered: A
5. Send Keys.TAB and verify the result says: You entered: TAB'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

driver=webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)
#1.Open the page and print the page heading.
driver.get("https://the-internet.herokuapp.com/key_presses")
driver.implicitly_wait(3)
print(driver.title)
actions = ActionChains(driver)

#2. Locate the input box using By.ID (id target)
box=driver.find_element(By.ID,"target")

#3. Send Keys.ENTER and verify the result text (id result) says: You entered: ENTER
actions.send_keys(Keys.ENTER).perform()
wait.until(EC.text_to_be_present_in_element((By.ID, "result"), "You entered: ENTER"))
msg=driver.find_element(By.ID,"result").text
print(msg)
assert "ENTER" in msg

#4. Send the letter A and verify the result says: You entered: A
actions.send_keys("a").perform()
msg=driver.find_element(By.ID,"result").text
print(msg)
assert "A" in msg

#5. Send Keys.TAB and verify the result says: You entered: TAB'''
actions.send_keys(Keys.TAB).perform()
msg=driver.find_element(By.ID,"result").text
print(msg)
assert "TAB" in msg