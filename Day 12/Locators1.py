from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)

driver.get('https://flipkart.com/')
driver.maximize_window()
driver.implicitly_wait(10)
driver.find_element(By.XPATH, '/div/div[2]/a').click()
driver.find_element(By.XPATH, '//*[@id="container"]/div/div[3]/div/div[2]/div/form/div[1]/input').send_keys('9665289207')
# driver.implicitly_wait(10)
# Button=driver.find_element(By.ID, 'Request OTP')
# Button.click()
# driver.implicitly_wait(10)





