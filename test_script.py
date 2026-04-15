from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

print("Sample test case started")

# Configure Chrome options
options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

# Initialize WebDriver
driver = webdriver.Chrome(options=options)

# Open Google
driver.get("https://www.google.com")

# Random delay to simulate human behavior
time.sleep(random.uniform(2,4))

# Wait for search box
wait = WebDriverWait(driver, 10)
search_box = wait.until(
    EC.presence_of_element_located((By.NAME, "q"))
)

# Type search query
search_box.send_keys("javatpoint")

# Random delay
time.sleep(random.uniform(2,4))

# Press Enter
search_box.send_keys(Keys.RETURN)

# Wait for results to load
time.sleep(random.uniform(3,5))

print("Search completed")

# Close browser
driver.quit()

print("Sample test case successfully completed")
