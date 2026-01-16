from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Create a new Chrome browser instance
driver = webdriver.Chrome()

# Open the website
driver.get("https://www.example.com")

# Print the page title
print("Page Title:", driver.title)

# Find heading and print its text
heading = driver.find_element(By.TAG_NAME, "h1")
print("Heading:", heading.text)

# Wait for a few seconds so you can see the page
time.sleep(10)

# Close the browser
driver.quit()
