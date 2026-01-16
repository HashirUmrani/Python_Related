from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically manage ChromeDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open login page
driver.get("https://practicetestautomation.com/practice-test-login/")

# Enter username
username = driver.find_element(By.ID, "username")
username.send_keys("student")

# Enter password
password = driver.find_element(By.ID, "password")
password.send_keys("Password123")

# Click submit button
submit_button = driver.find_element(By.ID, "submit")
submit_button.click()

# Wait for page to load
time.sleep(10)

# Verify success
print("Current URL:", driver.current_url)
print("Page Title:", driver.title)

# Check for success message
try:
    success_message = driver.find_element(By.CLASS_NAME, "post-title")
    print("Success Message:", success_message.text)
except:
    print("Login verification element not found")

# Close the browser
driver.quit()