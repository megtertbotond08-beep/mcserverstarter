
import os
import sys
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

SERVER = "viepermod.seedloaf.gg"
EMAIL = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

if not EMAIL or not PASSWORD:
    sys.exit("Missing GitHub secrets")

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

wait = WebDriverWait(driver, 40)

def click_text(text):
    xpath = (
        "//*[self::button or self::a or @role='tab']"
        f"[contains(normalize-space(.), '{text}')]"
    )
    wait.until(
        EC.element_to_be_clickable((By.XPATH, xpath))
    ).click()

def server_button(text):
    xpath = (
        f"//*[normalize-space(text())='{SERVER}']"
        f"/ancestor::*[.//button[contains(normalize-space(.), '{text}')]][1]"
        f"//button[contains(normalize-space(.), '{text}')]"
    )
    buttons = driver.find_elements(By.XPATH, xpath)
    return next(
        (b for b in buttons if b.is_displayed()),
        None
    )

stage = "Login page"

try:
    driver.get("https://accounts.seedloaf.com/sign-in")

    stage = "Email"
    email = wait.until(
        EC.visibility_of_element_located((
            By.CSS_SELECTOR,
            "input[type='email'], input[name='identifier'], input[placeholder='Enter your email address']"
        ))
    )
    email.send_keys(EMAIL)
    click_text("Continue")

    stage = "Password"
    password = wait.until(
        EC.visibility_of_element_located((
            By.CSS_SELECTOR, "input[type='password']"
        ))
    )
    password.send_keys(PASSWORD)
    click_text("Continue")

    stage = "Dashboard"
    wait.until(
        lambda d: "accounts.seedloaf.com" not in d.current_url
    )

    stage = "Shared worlds"
    click_text("Shared With You")

    stage = "Find server"
    button = wait.until(
        lambda d: server_button("Start World")
        or server_button("Stop World")
    )

    if "Stop World" in button.text:
        print("Server already running")
    else:
        stage = "Start server"
        button.click()

        stage = "Confirm server status"
        wait.until(
            lambda d: server_button("Stop World")
        )
        print("SUCCESS: Server started")

except Exception as error:
    print("FAILED AT:", stage)
    print("ERROR TYPE:", type(error).__name__)
    sys.exit(1)

finally:
    driver.quit()
