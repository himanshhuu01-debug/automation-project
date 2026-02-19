from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Chrome browser open karo
driver = webdriver.Chrome()
print("New XPath Logic Added")
print("himanshu")

# Google open karo
driver.get("https://www.google.com")

# Window maximize karo
driver.maximize_window()

# Search box find karo
search_box = driver.find_element(By.NAME, "q")

# Search keyword daalo
search_box.send_keys("Docker Selenium Tutorial")

# Enter press karo
search_box.send_keys(Keys.RETURN)

# 3 second wait for results
time.sleep(3)

# Page title print karo
print("Page Title is:", driver.title)

# Browser close karo
driver.quit()
