import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com")
driver.maximize_window()
time.sleep(3)
title = driver.title
print(title)
current_url = driver.current_url
print(current_url)
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.CSS_SELECTOR, "#login-button").click()
page_content = driver.find_element(By.TAG_NAME, "html").text
with open("Webpage_Task11.txt","w",encoding="utf8") as f:
    f.write(page_content)
time.sleep(3)
dashboardurl = driver.current_url
driver.close()
driver.quit()

