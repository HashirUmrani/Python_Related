from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# Automatically manage ChromeDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open login page
driver.get("https://practicetestautomation.com/practice-test-login/")

# Enter credentials
username = driver.find_element(By.ID, "username")
username.send_keys("student")

password = driver.find_element(By.ID, "password")
password.send_keys("Password123")

# Take screenshot before login
driver.save_screenshot("C:\\SeleniumPython\\before_login.png")
print("Screenshot saved: before_login.png")

# Click submit
submit_button = driver.find_element(By.ID, "submit")
submit_button.click()

time.sleep(2)

# Take screenshot after successful login
driver.save_screenshot("C:\\SeleniumPython\\after_login.png")
print("Screenshot saved: after_login.png")

print("Screenshots captured successfully!")

# Close the browser
driver.quit()