import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture(scope="function")
def driver():
    """Pytest fixture to initialize and clean up the Chrome WebDriver."""
    options = webdriver.ChromeOptions()
    options.binary_location = "/usr/bin/google-chrome"

    # Container-friendly settings required for Chrome to start in this environment
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    # Anti-bot bypass configurations to reduce Google blocking
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    # Initialize driver (Selenium 4 automatically manages the driver executable)
    driver = webdriver.Chrome(service=Service(), options=options)

    yield driver

    # Teardown: Close the browser after the test completes
    driver.quit()

def test_google_gmail_login(driver):
    """Verify that the Google sign-in page loads and exposes the email field."""
    driver.get("https://accounts.google.com/")

    wait = WebDriverWait(driver, 20)
    email_field = wait.until(EC.presence_of_element_located((By.ID, "identifierId")))

    assert email_field.is_displayed(), "The Google sign-in form did not load correctly."
    assert "Google" in driver.title or "Sign in" in driver.title
