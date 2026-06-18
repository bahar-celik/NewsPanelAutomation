import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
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


def test_admin_settings_update(driver):
    wait = WebDriverWait(driver, 15)

    driver.get("https://bulentdag.tr/admin")

    username_input = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    username_input.send_keys("bulent.dag@nowlsoft.com")

    driver.find_element(By.NAME, "password").send_keys("123456789A.")

    # Kritik hata düzeltildi: By.XPATH tamamen büyük harf yapıldı
    submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    driver.execute_script("arguments[0].click();", submit_button)

    time.sleep(5)
    print("\n[ADIM 1] Yönetici girişi başarıyla yapıldı.")

    # ==========================================
    # ADIM 2: AYARLAR VE SİSTEM (YÖNETİM MERKEZİ)
    # ==========================================
    driver.get("https://bulentdag.tr/admin/ayarlar")
    time.sleep(5)
    print("[ADIM 2] Ayarlar ve Sistem (Yönetim Merkezi) sayfası yüklendi.")

    # ==========================================
    # ADIM 3: SİTE AYARLARI KARTINA TIKLAMA
    # ==========================================
    # Ekran görüntüsündeki "Site Ayarları" alanına metin üzerinden nokta atışı tıklıyoruz
    site_ayarlari_kart = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Site Ayarları')]"))
    )
    driver.execute_script("arguments[0].click();", site_ayarlari_kart)
    print("[ADIM 3] Site Ayarları alt modülüne giriş yapıldı.")
    time.sleep(5)

    # ==========================================
    # ADIM 4: FORM ALANINI DOLDURMA VEYA SEÇME
    # ==========================================
    # Açılan sayfadaki arama kutusu olmayan gerçek form girdilerini arıyoruz
    text_inputs = driver.find_elements(By.XPATH, "//input[@type='text' and not(contains(@placeholder, 'ara'))]")

    if not text_inputs:
        text_inputs = driver.find_elements(By.TAG_NAME, "input")

    assert len(text_inputs) > 0, "Hata: Düzenlenebilecek bir form girdisi bulunamadı."

    target_input = text_inputs[0]
    test_value = "Bülent Dağ - Otomasyon Projesi"

    target_input.clear()
    target_input.send_keys(test_value)
    print(f"[ADIM 4] Form alanı yeni veriyle güncellendi: '{test_value}'")
    time.sleep(2)

    # ==========================================
    # ADIM 5: FORM KAYDETME / GÜNCELLEME
    # ==========================================
    save_button = driver.find_element(By.XPATH, "//button[@type='submit' or contains(., 'Güncelle') or contains(., 'Kaydet')]")
    driver.execute_script("arguments[0].click();", save_button)
    print("[ADIM 5] Değişiklikler kaydedildi.")

    time.sleep(5)

    # ==========================================
    # ADIM 6: DOĞRULAMA (Kalıcılık Kontrolü)
    # ==========================================
    driver.refresh()
    time.sleep(4)

    assert test_value in driver.page_source, "Hata: Kaydedilen veri sayfa kaynağında doğrulanamadı!"
    print("[PASSED] Ayarlar ve Sistem Modülü Doğru Sıralamayla Başarıyla Test Edildi!")