# import os

# from selenium import webdriver

# options = webdriver.ChromeOptions()
# options.add_argument("--no-sandbox")
# options.add_argument("--disable-dev-shm-usage")
# options.add_argument("--disable-gpu")
# options.add_argument("--remote-allow-origins=*")
# options.add_argument("--window-size=1920,1080")

# # Use a virtual display when running in this container.
# if os.environ.get("DISPLAY"):
#     options.add_argument("--headless=new")
# else:
#     options.add_argument("--headless=new")

# # Let Selenium Manager download the matching ChromeDriver automatically.
# driver = webdriver.Chrome(options=options)

# # Open a website
# driver.get("https://www.gmail.com")
# # print("Page title:", driver.title)

# # # Close the browser
# # driver.quit()