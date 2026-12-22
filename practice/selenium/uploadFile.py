'''Scenario — Upload a file
Practice URL: https://the-internet.herokuapp.com/upload
1. Scenario: A user uploads a document. First create a small text file, for example sample.txt, in your
project folder.
2. Open the page and locate the file input using By.ID (id file-upload).
3. Use send_keys() with the file's absolute path (build it with os.path.abspath). Do not click the input.
4. Click the Upload button (id file-submit).
5. Verify the heading says File Uploaded! and that the uploaded file name shown (id uploaded-files) is
sample.txt.'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
driver=webdriver.Chrome()
driver.maximize_window()

#2. Open the page and locate the file input using By.ID (id file-upload).
#3. Use send_keys() with the file's absolute path (build it with os.path.abspath). Do not click the input.
driver.get("https://the-internet.herokuapp.com/upload")
driver.implicitly_wait(3)
driver.find_element(By.ID, "file-upload").send_keys(r"C:\Users\Ashvini Jadhav\Documents\personal\pythonSeleniumPractice\sample.txt")

#4. Click the Upload button (id file-submit).
driver.find_element(By.ID,"file-submit").click()

#5. Verify the heading says File Uploaded! and that the uploaded file name shown (id uploaded-files) is sample.txt
msg=driver.find_element(By.TAG_NAME,"h3").text
print(msg)
assert "File Uploaded" in msg

