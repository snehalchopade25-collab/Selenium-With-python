from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()
driver.get("https://accounts.google.com/")

driver.find_element(By.ID, "identifierId").send_keys("snehalchopade25@gmail.com")
driver.find_element(By.ID, "identifierNext").click()

time.sleep(5)