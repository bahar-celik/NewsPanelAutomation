import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_haberler_page_loads(driver):
    wait = WebDriverWait(driver, 20)

    # admin login
    driver.get("https://bulentdag.tr/admin")
    username_input = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    username_input.send_keys("bulent.dag@nowlsoft.com")
    driver.find_element(By.NAME, "password").send_keys("123456789A.")
    submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    driver.execute_script("arguments[0].click();", submit_button)
    time.sleep(3)

    # navigate to haberler
    driver.get("https://bulentdag.tr/admin/haberler")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(2)

    assert "haberler" in driver.current_url.lower(), "URL does not contain 'haberler'"

    # light assertions: presence of heading/main/section/table or at least one link/button
    has_structure = bool(driver.find_elements(By.TAG_NAME, "h1") or
                         driver.find_elements(By.TAG_NAME, "main") or
                         driver.find_elements(By.TAG_NAME, "section") or
                         driver.find_elements(By.TAG_NAME, "table") or
                         driver.find_elements(By.TAG_NAME, "article") or
                         driver.find_elements(By.TAG_NAME, "a") or
                         driver.find_elements(By.TAG_NAME, "button"))
    assert has_structure, "Page does not contain expected structural elements"
