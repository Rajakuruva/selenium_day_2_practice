import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get('https://www.wikipedia.org')

search_bar1 = driver.find_element(By.ID, 'searchInput')
search_bar1.send_keys("Get search bar by using ID")
search_bar1.clear()

time.sleep(1)

search_bar2 = driver.find_element(By.CSS_SELECTOR, 'input#searchInput')
search_bar2.send_keys("Get search bar by using the CSS selector")
search_bar2.clear()

time.sleep(1)

search_bar3 = driver.find_element(By.XPATH, "//input[@id='searchInput']")
search_bar3.send_keys("Getting search bar by using x-path")

time.sleep(1)

driver.quit()