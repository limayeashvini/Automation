'''Scenario — Log in through a browser authentication pop-up
Practice URL: https://the-internet.herokuapp.com/basic_auth
1. Scenario: A page is protected by a browser login box (username admin, password admin). First open
the page normally and observe the pop-up — note that find_element() cannot reach it.
2. Open the page again with the credentials in the URL:
https://admin:admin@the-internet.herokuapp.com/basic_auth
3. Locate the page heading (h3) and verify it says Basic Auth.
4. Locate the paragraph text and verify it contains: Congratulations! You must have the proper
credentials.
5. In your notes, explain why this pop-up cannot be handled with switch_to.alert.'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

#1. Scenario: A page is protected by a browser login box (username admin, password admin). First open
#the page normally and observe the pop-up — note that find_element() cannot reach it.
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/basic_auth")
driver.implicitly_wait(3)

#2. Open the page again with the credentials in the URL
driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")

#3. Locate the page heading (h3) and verify it says Basic Auth.
print(driver.find_element(By.TAG_NAME,"h3").text)

#4. Locate the paragraph text and verify it contains: Congratulations!
msg=driver.find_element(By.TAG_NAME,"p").text
print(msg)
assert "Congratulations" in msg
