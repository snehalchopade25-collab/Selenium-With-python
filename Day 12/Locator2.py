from packaging import tags
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)

driver.get("https://google.com")
driver.maximize_window()
driver.implicitly_wait(10)
images=driver.find_element(By.CLASS_NAME, 'lnXdpd') #print multiple elements , will print no of images in webpage
# print(len(images))

links=driver.find_elements(By.TAG_NAME, 'a')   #32 - #print multiple elements , will print no of link in webpage
print(len(links))

