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

def test_admin_kategori_crud(driver):
    wait = WebDriverWait(driver, 15)
    
    # ==========================================
    # ADIM 1: PANEL GİRİŞİ
    # ==========================================
    driver.get("https://bulentdag.tr/admin")
    
    username_input = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    username_input.send_keys("bulent.dag@nowlsoft.com")
    
    driver.find_element(By.NAME, "password").send_keys("123456789A.")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    
    time.sleep(5)
    print("\n[ADIM 1] Giriş başarılı.")

    # ==========================================
    # ADIM 2: KATEGORİLER SAYFASINA GİDİŞ
    # ==========================================
    driver.get("https://bulentdag.tr/admin/kategoriler")
    time.sleep(5)
    print("[ADIM 2] Kategoriler listeleme sayfası yüklendi.")

    # ==========================================
    # ADIM 3: "YENİ EKLE" VEYA "KATEGORİ EKLE" BUTONUNA TIKLAMA
    # ==========================================
    # Sayfada direkt input yoksa, önce ekleme butonuna / modalına basmayı deneriz
    try:
        # İçinde 'Ekle', 'Yeni', 'Oluştur' geçen buton veya linkleri hedefle (Arama butonlarını elemek için)
        add_button = driver.find_element(By.XPATH, 
            "//a[contains(translate(text(), 'EKLE', 'ekle'), 'ekle') or contains(translate(text(), 'YENİ', 'yeni'), 'yeni')]" or 
            "//button[contains(translate(text(), 'EKLE', 'ekle'), 'ekle')]"
        )
        driver.execute_script("arguments[0].click();", add_button)
        print("[ADIM 3] 'Yeni Ekle' butonuna tıklandı, form/modal açılıyor...")
        time.sleep(3)
    except Exception as e:
        print("[INFO] Doğrudan tıklanacak buton bulunamadı, formun sayfada açık olduğu varsayılıyor.")

    # ==========================================
    # ADIM 4: DOĞRU INPUT ALANINI DOLDURMA (Arama Kutusu Hariç)
    # ==========================================
    unique_kategori = f"Otomasyon - {int(time.time())}"
    
    # Arama placeholder'ı İÇERMEYEN, adı 'name', 'title' veya 'kategori' olan girdiyi seçiyoruz
    input_xpath = (
        "//input[@name='name' or @name='title' or @name='kategori_adi']"
        "[not(contains(@placeholder, 'ara')) and not(contains(@placeholder, 'Search'))]"
    )
    
    try:
        kategori_girdi = wait.until(EC.presence_of_element_located((By.XPATH, input_xpath)))
        kategori_girdi.clear()
        kategori_girdi.send_keys(unique_kategori)
        print(f"[ADIM 4] Doğru girdi alanı bulundu ve veri yazıldı: {unique_kategori}")
    except:
        # Eğer yukarıdaki spesifik kural yemezse, sayfadaki arama olmayan ilk text girdisini zorla
        yedek_inputs = driver.find_elements(By.XPATH, "//input[@type='text' and not(contains(@placeholder, 'ara'))]")
        if yedek_inputs:
            yedek_inputs[0].clear()
            yedek_inputs[0].send_keys(unique_kategori)
            print(f"[ADIM 4 - Yedek] Arama harici ilk girdiye yazıldı: {unique_kategori}")
        else:
            raise Exception("Kategori adının yazılacağı input alanı kesinlikle tespit edilemedi.")

    # ==========================================
    # ADIM 5: FORMU KAYDETME/SUBMIT ETME
    # ==========================================
    # Formun içindeki gerçek Submit/Kaydet butonuna basıyoruz
    save_button = driver.find_element(By.XPATH, "//button[@type='submit' or contains(., 'Kaydet') or contains(., 'Ekle')]")
    driver.execute_script("arguments[0].click();", save_button)
    print("[ADIM 5] Kaydet butonuna basıldı.")
    
    time.sleep(5)

    # ==========================================
    # ADIM 6: DOĞRULAMA
    # ==========================================
    # Listeye geri dönüp eklediğimiz değerin sayfada listelenip listelenmediğine bakıyoruz
    driver.get("https://bulentdag.tr/admin/kategoriler")
    time.sleep(4)
    
    assert unique_kategori in driver.page_source, f"Hata: '{unique_kategori}' listede bulunamadı!"
    print(f"\n[TEBRİKLER - PASSED] '{unique_kategori}' başarıyla eklendi ve listede doğrulandı!")