'''Right-click menu and alert
Practice URL: https://the-internet.herokuapp.com/context_menu
1. Open the page and locate the box using By.ID (id hot-spot).
2. Right-click the box with ActionChains(driver).context_click(box).perform() (Day 3).
3. Wait for the alert with EC.alert_is_present() and switch to it (Day 2).
4. Assert the alert text is: You selected a context menu
5. Accept the alert and assert that no alert is open any more — driver.switch_to.alert should raise
NoAlertPresentException.'''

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
driver.get("https://the-internet.herokuapp.com/context_menu")
wait = WebDriverWait(driver, 10)

#1. Open the page and locate the box using By.ID (id hot-spot).
box=driver.find_element(By.ID,"hot-spot")
ActionChains(driver).context_click(box).perform()

#3. Wait for the alert  and switch to it
alert=wait.until(EC.alert_is_present())
driver.switch_to.alert

#4. Assert the alert text
msg=alert.text
print(msg)

#Accept the alert and assert that no alert is open any more 
alert.accept()
try:
    driver.switch_to.alert

except NoAlertPresentException:
    print("Alert closed")






