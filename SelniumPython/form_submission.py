from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically manage ChromeDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open form page
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Fill text input
text_input = driver.find_element(By.ID, "my-text-id")
text_input.send_keys("Test User")

# Fill password
password_field = driver.find_element(By.NAME, "my-password")
password_field.send_keys("password123")

# Fill textarea
textarea = driver.find_element(By.NAME, "my-textarea")
textarea.send_keys("This is a test message from Python Selenium")

# Click submit button
submit_button = driver.find_element(By.TAG_NAME, "button")
submit_button.click()

# Wait for submission
time.sleep(2)

# Print result
print("Form submitted successfully!")
print("Current URL:", driver.current_url)

# Close the browser
driver.quit()