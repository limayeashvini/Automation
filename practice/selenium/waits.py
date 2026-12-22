'''https://the-internet.herokuapp.com/dynamic_controls
1. Open the page. Click the Remove button next to the checkbox.
2. Wait (explicit wait, no time.sleep()) until the message It's gone! appears, then assert it.
3. Click the Enable button next to the disabled text box.
4. Wait until the text box is enabled (EC.element_to_be_clickable), then assert is_enabled() is True and
the message It's enabled! is shown.
5. Type Day 11 practice in the text box and assert get_attribute("value") returns that text (Selenium
question 2).'''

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
driver.get("https://the-internet.herokuapp.com/dynamic_controls")
wait = WebDriverWait(driver, 10)

#1. Open the page. Click the Remove button next to the checkbox.
driver.find_element(By.XPATH,"//button[text()='Remove']").click()

#2. Wait (explicit wait, no time.sleep()) until the message It's gone! appears,
#  then assert it.

msgEle=By.XPATH,"//p[@id='message']"

msg=wait.until(EC.visibility_of_element_located(msgEle)).text
assert "gone" in msg

#3. Click the Enable button next to the disabled text box.
AddButton=(By.XPATH,"//button[text()='Add']")
wait.until(EC.visibility_of_element_located(AddButton)).click()

#4. Wait until the text box is enabled (EC.element_to_be_clickable), 
# then assert is_enabled() is True and the message It's enabled! is shown.
msg=wait.until(EC.visibility_of_element_located(msgEle)).text
assert "back" in msg


