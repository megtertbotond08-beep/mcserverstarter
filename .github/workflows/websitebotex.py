
import time
from urllib.parse import urlsplit
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

options = Options()
options.binary_location = "/opt/chrome/chrome"
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(
    service=Service("/usr/local/bin/chromedriver"),
    options=options
)

try:
    driver.get("https://accounts.seedloaf.com/sign-in")
    time.sleep(20)

    url = urlsplit(driver.current_url)
    print("PAGE:", url.hostname, url.path)
    print("TITLE:", driver.title)
    print("BODY:", driver.find_element(By.TAG_NAME, "body").text[:1500])

    for field in driver.find_elements(By.TAG_NAME, "input"):
        print("INPUT:",
              field.get_attribute("type"),
              field.get_attribute("name"),
              field.get_attribute("id"))

    print("IFRAMES:", len(driver.find_elements(By.TAG_NAME, "iframe")))

finally:
    driver.quit()
