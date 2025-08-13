import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get('https://www.wikipedia.org')

driver.find_element(By.PARTIAL_LINK_TEXT, 'nglish').click()

print("Title of englsh link : ", driver.title)

time.sleep(1)

header_of_english_page = driver.find_element(By.TAG_NAME, 'h1')
print("H1 Tag name text:", header_of_english_page.text)

heading = driver.find_element(By.TAG_NAME, "h1")
print("Tag name text:", heading.text)

driver.back()

time.sleep(2)

driver.quit()