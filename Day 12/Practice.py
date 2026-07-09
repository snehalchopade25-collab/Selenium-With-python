from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
# Create Chrome WebDriver instance
service = ChromeService(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
# Open a website
driver.get("https://www.google.com")
# Close the browser
driver.quit()