'''Scenario — Select an option from a dropdown
Practice URL: https://the-internet.herokuapp.com/dropdown
1. Scenario: A user chooses an option from a dropdown list. Open the page and print the page heading.
2. Locate the dropdown using By.ID (id dropdown) and create a Select object.
3. Print the text of every option using the options property.
4. Select Option 2 using select_by_visible_text() and verify first_selected_option shows Option 2.
5. Select Option 1 using select_by_value("1") and verify the selection changed to Option 1.'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.select import Select

#goto url print heading
driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)
driver.get("https://the-internet.herokuapp.com/dropdown")
print(driver.title)

#2. Locate the dropdown using By.ID (id dropdown) and create a Select object.
select=Select(driver.find_element(By.ID,"dropdown"))

#3. Print the text of every option using the options property.
options=select.options
for option in options:
    print(option.text)

#4. Select Option 2 using select_by_visible_text() and verify first_selected_option shows Option 2.
select.select_by_visible_text("Option 2")

#5. Select Option 1 using select_by_value("1") and verify the selection changed to Option 1.'''
select.select_by_value("1")
selected=select.first_selected_option.text
print(f"Selected option is:- {select.first_selected_option.text}")
assert "Option 1" in selected


