from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Path ke profil Chrome
user_data_dir = r"C:\Users\Avoloid\AppData\Local\Google\Chrome\User Data"
profile_dir = "Profile 1"

# Konfigurasi ChromeOptions
chrome_options = Options()
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
chrome_options.add_argument(f"--profile-directory={profile_dir}")
chrome_options.add_argument("--remote-debugging-port=9222")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option('useAutomationExtension', False)

# Buat driver Selenium
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

# Tunggu agar profil dimuat
time.sleep(5)

# Buka halaman ekstensi Trust Wallet
try:
    driver.get("chrome-extension://egjidjbpglichdcondbcbdnbeeppgdph/home.html#/onboarding/")
    print("Halaman ekstensi berhasil dimuat.")

    # Tambahkan logika input otomatis di sini
    input("Tekan Enter untuk menutup browser...")
except Exception as e:
    print(f"Error terjadi: {e}")
finally:
    driver.quit()
