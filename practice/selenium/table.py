'''Scenario — Find the highest amount due in a web table
Practice URL: https://the-internet.herokuapp.com/tables
1. Locate all rows of the first table: //table[@id='table1']/tbody/tr. Print the number of rows.
2. For each row, read the First Name, Last Name and Due cells using .// inside the row (Selenium
question 2).
3. Convert each Due value (for example $50.00) to a float.
4. Find the person with the highest amount due and print their full name and amount.
5. Assert that the highest amount is greater than 0.'''


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/tables")
driver.implicitly_wait(3)
print(driver.title)

#1. Locate all rows of the first table: //table[@id='table1']/tbody/tr. 
# Print the number of rows.

rows=driver.find_elements(By.XPATH,"//table[@id='table1']/tbody/tr")
print(len(rows))

#2. For each row, read the First Name, Last Name and Due cells using .
# // inside the row (Selenium question 2).
#3. Convert each Due value (for example $50.00) to a float.
#4. Find the person with the highest amount due and print their full name and amount.
#5. Assert that the highest amount is greater than 0.'''

maxamt=0
maxname=''
maxsirname=''
for r in rows:

    lastname=r.find_element(By.XPATH,".//td[1]").text
    firstname=r.find_element(By.XPATH,".//td[2]").text
    dueCells = float(r.find_element(By.XPATH, ".//td[4]").text.replace("$", ""))
    if maxamt<dueCells:
        maxamt=dueCells
        maxname=firstname
        maxsirname=lastname
print(f"person with max due is {maxname} {maxsirname} {maxamt}")
assert maxamt>0
    




