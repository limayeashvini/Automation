'''Tick all the checkboxes
Practice URL: https://the-internet.herokuapp.com/checkboxes
1. Scenario: A user must make sure every checkbox on a form is ticked. Open the page and print the
page heading.
2. Locate all checkboxes using find_elements() with a CSS selector (input[type='checkbox']) and print
how many there are.
3. Loop through them and print each checkbox's state using is_selected().
4. Click only the checkboxes that are not already selected.
5. Verify that every checkbox now returns True for is_selected() and print the final states.'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
driver=webdriver.Chrome()
driver.maximize_window()

#1.Open the page and print the page heading.
driver.get("https://the-internet.herokuapp.com/checkboxes")
driver.implicitly_wait(3)
print(driver.title)

#2. Locate all checkboxes using find_elements() with a CSS selector (input[type='checkbox']) and print how many there are
chkboxes=driver.find_elements(By.XPATH,"//form[@id='checkboxes']/input")
print(f"number of checkboxes are:- {len(chkboxes)}")

#3. Loop through them and print each checkbox's state using is_selected().
#4. Click only the checkboxes that are not already selected.
for i, ch in enumerate(chkboxes, start=1):
    print(f"checkbox {i} is selected? {ch.is_selected()}")
    if ch.is_selected()==False:
        ch.click()

#5. Verify that every checkbox now returns True for is_selected() and print the final states.
value=False
for i, ch in enumerate(chkboxes, start=1):
    print(f"checkbox {i} is selected? {ch.is_selected()}")
    if ch.is_selected()==True:
        value=True
    else:
        value=False

assert value==True


