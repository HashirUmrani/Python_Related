from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Automatic ChromeDriver management (NO service line!)
driver = webdriver.Chrome()

# Open Google
driver.get("https://www.google.com")

# Find search box and enter text
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("University of Sindh Jamshoro")
search_box.send_keys(Keys.RETURN)

# Wait for 3 seconds
time.sleep(10)

# Print search results page title
print("Search Title:", driver.title)

# Close the browser
driver.quit()