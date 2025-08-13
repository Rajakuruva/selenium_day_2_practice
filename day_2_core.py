from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.wikipedia.org")

# 1. By.ID
search_box = driver.find_element(By.ID, "searchInput")
search_box.send_keys("Selenium (software)")
time.sleep(1)

# 2. By.NAME
search_box = driver.find_element(By.NAME, "search")
search_box.clear()
search_box.send_keys("Python (programming language)")
time.sleep(1)

# 3. By.CLASS_NAME
search_lang = driver.find_element(By.CLASS_NAME, "langlist-large")
print("Class name element text:", search_lang.text[:50])

# 4. By.TAG_NAME
heading = driver.find_element(By.TAG_NAME, "h1")
print("Tag name text:", heading.text)

# 5. By.LINK_TEXT
# driver.find_element(By.LINK_TEXT, "English").click()
# time.sleep(1)
# driver.back()

# 6. By.PARTIAL_LINK_TEXT
driver.find_element(By.PARTIAL_LINK_TEXT, "nglish").click()
time.sleep(1)
driver.back()

# 7. By.CSS_SELECTOR
search_box = driver.find_element(By.CSS_SELECTOR, "input#searchInput")
search_box.clear()
search_box.send_keys("Automation")
time.sleep(1)

# 8. By.XPATH
search_box = driver.find_element(By.XPATH, "//input[@id='searchInput']")
search_box.clear()
search_box.send_keys("WebDriver")
time.sleep(1)

driver.quit()
