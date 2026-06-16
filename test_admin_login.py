import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    yield driver
    driver.quit()

def test_successful_login(driver):
    # 1. Giriş sayfasına git
    driver.get("https://bulentdag.tr/admin")
    time.sleep(2)
    
    # 2. Kullanıcı adı alanını doldur
    username_input = driver.find_element(By.NAME, "email")
    username_input.send_keys("bulent.dag@nowlsoft.com")
    
    # 3. Şifre alanını doldur
    password_input = driver.find_element(By.NAME, "password")
    password_input.send_keys("123456789A.")
    
    # 4. Giriş Yap butonuna tıkla
    login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    login_button.click()
    
    time.sleep(5)
    
    # 5. Başarı Doğrulaması
    current_url = driver.current_url
    assert "login" not in current_url, f"Giriş başarısız! Hala login sayfasındayız: {current_url}"
    print("\n[BAŞARILI] TS_001: Başarılı Giriş Testi Başarıyla Geçti!")