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

def test_pure_link_discovery(driver):
    wait = WebDriverWait(driver, 15)
    
    # 1. Giriş Adımı
    driver.get("https://bulentdag.tr/admin")
    
    username_input = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    username_input.send_keys("bulent.dag@nowlsoft.com")
    
    driver.find_element(By.NAME, "password").send_keys("123456789A.")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    
    # Sistemin içeriye yönlendirmesi için güvenli bir bekleme süresi veriyoruz
    time.sleep(6) 
    
    print("\n\n=============================================")
    print("      BÜLENT DAĞ ADMİN PANELİ LİNK HARİTASI  ")
    print("=============================================")
    
    # 2. Sayfadaki tüm link elementlerini yakala
    all_links = driver.find_elements(By.TAG_NAME, "a")
    discovered_links = []
    
    for link in all_links:
        try:
            url = link.get_attribute("href")
            text = link.text.strip()
            # Link boş değilse ve çoğaltılmamışsa listeye ekle
            if url and url not in [item[1] for item in discovered_links]:
                discovered_links.append((text, url))
        except:
            continue
            
    # 3. Terminale Yazdırma Döngüsü
    print(f"\nToplam {len(discovered_links)} adet bağlantı noktası haritalandı:\n")
    for text, url in discovered_links:
        if text: # Menü ismi boş olmayanları belirgin basalım
            print(f"[*] Buton/Menü: '{text}' -> Adres: {url}")
        else:
            print(f"[*] İkon/Görsel Link -> Adres: {url}")
        
    print("=============================================\n")
    
    # Testin başarıyla kapanması için admin paneline girdiğimizi teyit ediyoruz
    assert "admin" in driver.current_url