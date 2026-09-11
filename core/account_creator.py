import os
import threading
import time
from typing import Callable, List, Optional

from config import (
    DEFAULT_PASSWORD,
    DEFAULT_USER_AGENT,
    LOGIN_URL,
    SIGNUP_URL,
    WEB_DRIVER_TIMEOUT,
)
from core.email_service import GuerrillaEmailService
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class DriverManager:
    """Thread-safe manager for active Selenium webdriver instances."""

    def __init__(self):
        self._drivers: List[webdriver.Chrome] = []
        self._lock = threading.Lock()

    def add(self, driver: webdriver.Chrome):
        with self._lock:
            self._drivers.append(driver)

    def remove(self, driver: webdriver.Chrome):
        with self._lock:
            if driver in self._drivers:
                self._drivers.remove(driver)

    def close_all(self):
        with self._lock:
            for driver in self._drivers[:]:
                try:
                    driver.quit()
                except Exception:
                    pass
            self._drivers.clear()


class AccountCreator:
    """Handles MovieFlow automated account creation flow."""

    def __init__(
        self,
        driver_manager: DriverManager,
        password: str = DEFAULT_PASSWORD,
        user_agent: str = DEFAULT_USER_AGENT,
    ):
        self.driver_manager = driver_manager
        self.password = password
        self.user_agent = user_agent
        self.email_service = GuerrillaEmailService(user_agent=self.user_agent)

    def _build_driver(self) -> webdriver.Chrome:
        """Create a Chrome WebDriver instance with stealth configuration."""
        opts = webdriver.ChromeOptions()
        opts.add_argument("--disable-blink-features=AutomationControlled")
        opts.add_argument("--disable-gpu")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--window-size=1280,720")
        opts.add_argument(f"user-agent={self.user_agent}")
        opts.add_experimental_option("excludeSwitches", ["enable-automation"])
        opts.add_experimental_option("useAutomationExtension", False)

        service = Service()
        driver = webdriver.Chrome(service=service, options=opts)
        driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )
        return driver

    def create(
        self,
        index: int,
        log: Callable[[str], None],
        stop_check: Optional[Callable[[], bool]] = None,
    ) -> bool:
        """
        Execute full account creation workflow.
        Returns True on success, False on failure.
        """
        driver: Optional[webdriver.Chrome] = None

        def is_stopped() -> bool:
            return bool(stop_check and stop_check())

        try:
            if is_stopped():
                return False

            log(f"[{index}] Menyiapkan browser...")
            driver = self._build_driver()
            self.driver_manager.add(driver)

            # 1. Dapatkan Email Sementara
            email, sid = self.email_service.get_email()
            if not email or not sid:
                log(f"[{index}] Gagal mendapatkan email dari GuerrillaMail")
                return False

            log(f"[{index}] Email diperoleh: {email}")

            if is_stopped():
                return False

            # 2. Buka Halaman Pendaftaran
            log(f"[{index}] Membuka halaman signup...")
            driver.get(SIGNUP_URL)
            wait = WebDriverWait(driver, WEB_DRIVER_TIMEOUT)

            email_input = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
            )
            email_input.clear()
            email_input.send_keys(email)

            pwd_input = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
            )
            pwd_input.clear()
            pwd_input.send_keys(self.password)

            if is_stopped():
                return False

            # 3. Klik Tombol Sign Up
            signup_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Sign Up')]")
            driver.execute_script("arguments[0].click();", signup_btn)
            log(f"[{index}] Formulir signup berhasil dikirim")

            # 4. Tunggu Link Verifikasi Masuk
            log(f"[{index}] Menunggu link verifikasi email...")
            link = self.email_service.extract_verification_link(sid, stop_check=stop_check)
            if not link:
                if is_stopped():
                    log(f"[{index}] Proses dihentikan pengguna")
                else:
                    log(f"[{index}] Timeout: Link verifikasi tidak ditemukan")
                return False

            if is_stopped():
                return False

            # 5. Eksekusi Verifikasi
            log(f"[{index}] Mengakses link verifikasi...")
            driver.get(link)
            time.sleep(3)

            current_url = driver.current_url.lower()
            if any(key in current_url for key in ["dashboard", "home", "app"]):
                log(f"[{index}] Akun berhasil terverifikasi & otomatis masuk")
            else:
                log(f"[{index}] Melakukan login manual...")
                if is_stopped():
                    return False

                driver.get(LOGIN_URL)
                time.sleep(2)

                if is_stopped():
                    return False

                login_wait = WebDriverWait(driver, WEB_DRIVER_TIMEOUT)
                email_field = login_wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email'], #email"))
                )
                email_field.clear()
                email_field.send_keys(email)

                pwd_field = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
                pwd_field.clear()
                pwd_field.send_keys(self.password)

                submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
                driver.execute_script("arguments[0].click();", submit_btn)
                time.sleep(2)

            log(f"[{index}] Selesai! Akun aktif: {email} | Password: {self.password}")
            return True

        except Exception as err:
            log(f"[{index}] Error: {err}")
            if driver:
                try:
                    driver.save_screenshot(f"error_account_{index}.png")
                except Exception:
                    pass
                try:
                    driver.quit()
                    self.driver_manager.remove(driver)
                except Exception:
                    pass
            return False
