import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Bu fixture her testten önce otomatik olarak login olur ve hazır korunaklı driver'ı teslim eder
@pytest.fixture
def logged_in_driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    # Giriş Yapılıyor
    driver.get("https://bulentdag.tr/admin")
    driver.find_element(By.NAME, "email").send_keys("bulent.dag@nowlsoft.com")
    driver.find_element(By.NAME, "password").send_keys("123456789A.")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(4) # Panel sayfasına geçiş için bekleme
    
    yield driver
    driver.quit()

# TS_005: Sol Menü Linklerinin Erişilebilirlik Testi
def test_sidebar_navigation(logged_in_driver):
    driver = logged_in_driver
    
    # Örnek Senaryo: Sol menüde genellikle Haberler veya Ayarlar gibi butonlar olur.
    # Burada panelin yapısına göre link metni (LINK_TEXT) veya kısmi metin (PARTIAL_LINK_TEXT) kullanacağız.
    try:
        # Menüde 'Haber' veya 'Kategori' içeren bir elemente tıklamayı simüle ediyoruz
        # NOT: Sitedeki menü isimlerine göre "Haberler", "İçerik", "Ayarlar" olarak güncellenebilir.
        menu_element = driver.find_element(By.PARTIAL_LINK_TEXT, "Haber")
        menu_element.click()
        time.sleep(2)
        
        # Tıklandıktan sonra sayfa başlığını veya URL'i doğruluyoruz
        assert "haber" in driver.current_url.lower(), "Haberler sayfasına geçiş yapılamadı!"
        print("\n[PASSED] TS_005: Sol Menü Navigasyon Testi Başarılı!")
        
    except Exception as e:
        # Eğer element bulunamazsa sayfadaki mevcut linkleri terminale basar ki doğru ismi görebilelim
        print(f"\n[INFO] Belirtilen menü elemanı bulunamadı, mevcut linkler inceleniyor...")
        links = driver.find_elements(By.TAG_NAME, "a")
        print("Sayfadaki Mevcut Menü Link Metinleri:")
        for link in links[:15]: # İlk 15 linki listele
            if link.text:
                print(f"- {link.text}")
        raise e