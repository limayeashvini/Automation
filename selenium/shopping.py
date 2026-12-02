'''End-to-end purchase on a demo shop (interview take-home style)
Practice URL: https://www.saucedemo.com
1. Log in with username standard_user and password secret_sauce. Verify the Products page is shown.
2. Negative check first: log in with locked_out_user / secret_sauce and verify the error message says
the user has been locked out.
3. Sort the products by Price (low to high). Read all prices, convert them to float and assert the list
equals sorted(prices).
4. Add the two cheapest products to the cart. Verify the cart badge shows 2.
5. Open the cart and verify both product names and prices match what you added.
6. Click Checkout, enter first name, last name and postal code, and continue.
7. On the overview page, read Item total, Tax and Total. Assert Item total equals the sum of the two
prices and Total equals Item total + Tax (round to 2 decimals).
8. Click Finish and verify the confirmation heading says: Thank you for your order!'''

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
driver.get("https://www.saucedemo.com")
wait = WebDriverWait(driver, 10)
driver.implicitly_wait(3)


#2. Negative check first: log in with locked_out_user / secret_sauce and verify 4
# the error message says the user has been locked out.
driver.find_element(By.ID,"user-name").send_keys("locked_out_user")
driver.find_element(By.ID,"password").send_keys("secret_sauce")
driver.find_element(By.ID,"login-button").click()

errortag=By.TAG_NAME,"h3"
wait.until(EC.visibility_of_element_located(errortag))
errorMsg=driver.find_element(By.TAG_NAME,"h3").text
assert "locked out" in errorMsg
print(errorMsg)

#1. Log in with username standard_user and password secret_sauce. Verify the Products page is shown.
driver.find_element(By.ID,"user-name").clear()
driver.find_element(By.ID,"user-name").send_keys("standard_user")
driver.find_element(By.ID,"password").clear()
driver.find_element(By.ID,"password").send_keys("secret_sauce")
driver.find_element(By.ID,"login-button").click()

wait.until(EC.visibility_of_element_located((By.XPATH,"//span[text()='Products']")))
prodpage=driver.find_element(By.XPATH,"//span[text()='Products']").text
assert "Products" in prodpage

'''3. Sort the products by Price (low to high). Read all prices, convert them to float and assert the list
equals sorted(prices).'''
wait.until(EC.visibility_of_element_located((By.XPATH,"//select[@data-test='product-sort-container']")))
sorting=driver.find_element(By.XPATH,"//select[@data-test='product-sort-container']")
dropdown=Select(sorting)
dropdown.select_by_visible_text("Price (low to high)")
prices=driver.find_elements(By.XPATH,"//div[@data-test='inventory-item-description']/div[2]/div")
orgamount=[]
sortedamount=[]
for price in prices:
    p=price.text
    num=p.split("$")
    amount=float(num[1])
    orgamount.append(amount)




sortedamount=orgamount
temp=orgamount
sortedamount=sorted(temp)
assert orgamount==sortedamount

#4. Add the two cheapest products to the cart. Verify the cart badge shows 2.
itemName=[]
itemPrice=[]
items=driver.find_elements(By.XPATH,"//div[@data-test='inventory-item-description']/div[2]/button")
names=driver.find_elements(By.XPATH,"//div[@data-test='inventory-item-description']/div[1]/a/div")

for i in range(0,2):
    items[i].click()
    itemName.append(names[i].text)
    itemPrice.append(orgamount[i])


iteminCart=driver.find_element(By.XPATH,"//span[@data-test='shopping-cart-badge']").text
assert iteminCart=="2"

#5. Open the cart and verify both product names and prices match what you added.

driver.find_element(By.XPATH,"//a[@data-test='shopping-cart-link']").click()
cartitemList=[]
cartitemPriceList=[]
cartItems=driver.find_elements(By.XPATH,"//div[@data-test='inventory-item']/div[2]/a/div")
cartItemPrices=driver.find_elements(By.XPATH,"//div[@data-test='inventory-item']/div[2]/div[2]/div")
for item in cartItems:
    i=item.text
    cartitemList.append(i)
for price1 in cartItemPrices:
    p=price1.text
    num=p.split("$")
    amount=float(num[1])
    cartitemPriceList.append(amount)

assert itemName==cartitemList
assert itemPrice==cartitemPriceList


#6. Click Checkout, enter first name, last name and postal code, and continue.
totalPrice=0
for i in itemPrice:
    totalPrice=totalPrice+i

driver.find_element(By.ID,"checkout").click()
driver.find_element(By.ID,"first-name").send_keys("aaaaaa")
driver.find_element(By.ID,"last-name").send_keys("bbbbbbb")
driver.find_element(By.ID,"postal-code").send_keys("434567")
driver.find_element(By.ID,"continue").click()

'''7. On the overview page, read Item total, Tax and Total. Assert Item total equals the sum of the two
prices and Total equals Item total + Tax (round to 2 decimals).'''
itemTotalInfo=driver.find_element(By.XPATH,"//div[@data-test='subtotal-label']").text

itemTotalOld=itemTotalInfo.split("$")
itemTotal=itemTotalOld[1]
assert float(itemTotal)==float(totalPrice)

taxamtInfo=driver.find_element(By.XPATH,"//div[@data-test='tax-label']").text
TaxTotal=taxamtInfo.split("$")
taxamt=TaxTotal[1]

actTotalInfo=driver.find_element(By.XPATH,"//div[@data-test='total-label']").text
actTotalold=actTotalInfo.split("$")
actTotal=actTotalold[1]
expTotal=float(itemTotal)+float(taxamt)
assert float(expTotal)==float(actTotal)

#8. Click Finish and verify the confirmation heading says: Thank you for your order!'''
driver.find_element(By.ID,"finish").click()
msg=driver.find_element(By.XPATH,"//h2[@data-test='complete-header']").text
assert "Thank you for your order!" in msg










    






