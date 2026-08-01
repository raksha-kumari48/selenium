from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

# Setup Chrome driver automatically (no manual install needed)
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Open Google
driver.get("https://www.cricbuzz.com")
driver.maximize_window()

# Search for Cricbuzz


time.sleep(5)

# Close browser
driver.quit()