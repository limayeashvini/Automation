'''Scenario — Accept a simple JavaScript alert
Practice URL: https://the-internet.herokuapp.com/javascript_alerts
1. Scenario: A user clicks a button that shows a pop-up alert. Open the page and print the page heading.
2. Locate the 'Click for JS Alert' button using XPath (e.g. //button[text()='Click for JS Alert']) and click it.
3. Switch to the alert using driver.switch_to.alert and print the alert text.
4. Accept the alert using accept().
5. Read the result text (id result) and verify it says: You successfully clicked an alert'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.implicitly_wait(3)

#switch to alert
driver.find_element(By.XPATH,"//button[text()='Click for JS Alert']").click()
alert=driver.switch_to.alert
print(alert.text)
alert.accept()
results=driver.find_element(By.XPATH,"//p[@id='result']").text
print(results)
assert "successfully clicked an alert" in results


