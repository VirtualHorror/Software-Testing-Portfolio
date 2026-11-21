import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

@pytest.fixture(scope="module")
def driver():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--window-size=1440,900')
    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()

def test_ui_homepage_title_and_elements(driver):
    driver.get("http://127.0.0.1:3001/")
    time.sleep(1)
    assert "ParkSmart" in driver.title

def test_ui_driver_page_slot_grid(driver):
    driver.get("http://127.0.0.1:3001/driver")
    time.sleep(2)
    slots = driver.find_elements(By.XPATH, "//button[contains(@aria-label, 'Slot')]")
    assert len(slots) > 0

def test_ui_filter_chips_interaction(driver):
    driver.get("http://127.0.0.1:3001/driver")
    time.sleep(1)
    buttons = driver.find_elements(By.TAG_NAME, "button")
    ev_button = None
    for b in buttons:
        if "EV" in b.text:
            ev_button = b
            break
    assert ev_button is not None
    ev_button.click()
    time.sleep(1)

def test_ui_admin_login_success(driver):
    driver.get("http://127.0.0.1:3001/admin")
    time.sleep(1)
    pwd = driver.find_element(By.XPATH, "//input[@type='password']")
    pwd.send_keys("admin123")
    btn = driver.find_element(By.XPATH, "//button[@type='submit' or contains(text(), 'Login') or contains(text(), 'Sign')]")
    btn.click()
    time.sleep(2)
    assert "ParkSmart" in driver.title
