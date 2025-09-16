from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# --- Setup Chrome (uses correct driver automatically) ---
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 20)

def accept_cookies_if_shown():
    # Netflix shows different cookie buttons by region; try a few common ones.
    selectors = [
        'button[data-uia="gdpr_confirm_accept"]',
        'button[data-uia="cookie-disclosure-button-accept"]',
        'button:has([data-uia="cookie-disclosure-button-accept"])',
        'button:has(span:text("Accept"))',
        'button:has(span:text("I Accept"))',
    ]
    for sel in selectors:
        try:
            btn = WebDriverWait(driver, 3).until(EC.element_to_be_clickable((By.CSS_SELECTOR, sel)))
            btn.click()
            return
        except Exception:
            pass  # not present; try next

def sign_in():
    # Go directly to the login page to avoid brittle home-page selectors
    driver.get("https://www.netflix.com/in/login")
    accept_cookies_if_shown()

    # Wait for login inputs
    email_input = wait.until(EC.visibility_of_element_located((By.ID, "id_userLoginId")))
    pass_input  = wait.until(EC.visibility_of_element_located((By.ID, "id_password")))

    email = input("Enter the mail ID: ")
    password = input("Enter password: ")

    email_input.clear(); email_input.send_keys(email)
    pass_input.clear();  pass_input.send_keys(password)

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # After submit, either we go to browse (success) or see an error message (bad creds / no account)
    try:
        # success condition
        WebDriverWait(driver, 10).until(EC.url_contains("/browse"))
        print("Login succeeded (navigated to browse).")
    except Exception:
        # look for a generic error container Netflix shows on login errors
        # try a few possibilities
        err_text = ""
        for locator in [
            (By.CSS_SELECTOR, '[data-uia="text"] .ui-message-contents'),
            (By.CSS_SELECTOR, '.ui-message-contents'),
            (By.XPATH, "//*[contains(@class,'ui-message') or contains(@data-uia,'error')]"),
        ]:
            try:
                msg = WebDriverWait(driver, 2).until(EC.visibility_of_element_located(locator))
                err_text = msg.text.strip()
                break
            except Exception:
                pass

        if err_text:
            print("Login error shown by Netflix:", err_text)
        else:
            print("Login did not succeed and no clear error message was found.")

def profile_select():
    # Only relevant if login succeeds and you have multiple profiles.
    try:
        prof = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="appMountPoint"]//ul/li[1]/div/a'))
        )
        prof.click()
        WebDriverWait(driver, 10).until(EC.url_contains("/browse"))
    except Exception:
        # If there’s no profile chooser (single profile or login failed), just continue.
        pass

def tv_shows():
    # Navigate to TV Shows only if we’re logged in
    try:
        nav_tv = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="appMountPoint"]//ul/li[3]/a'))
        )
        nav_tv.click()
        # open Genres dropdown if it exists in your UI
        try:
            WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, '//span[text()="Genres"]'))
            ).click()
        except Exception:
            pass
    except Exception:
        print("Could not open TV Shows (likely not logged in).")

def search():
    # Netflix search on the browse UI
    try:
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-uia="search-box-launcher"]'))
        ).click()
        movname = input("Enter the name of movie or series you want to search: ")
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-uia="search-box-input"]'))
        )
        search_box.send_keys(movname + Keys.RETURN)
        time.sleep(2)
    except Exception:
        print("Search UI not available (likely not logged in).")

# --- Run ---
sign_in()
profile_select()
tv_shows()
search()
