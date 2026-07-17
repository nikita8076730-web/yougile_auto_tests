import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from config.settings import settings
import os
import time


# Функция для поиска драйвера в разных местах
def find_chromedriver():
    # Пути для поиска
    possible_paths = [
        "C:\\chromedriver\\chromedriver.exe",
        "C:\\chromedriver\\chromedriver-win64\\chromedriver.exe",
        os.path.join(os.getcwd(), "chromedriver.exe"),
        os.path.join(os.getcwd(), "drivers", "chromedriver.exe"),
        os.path.join(os.getcwd(), "venv", "chromedriver.exe"),
        "chromedriver.exe"  # Если в PATH
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            print(f"✅ Найден драйвер: {path}")
            return path
    
    print("❌ Драйвер не найден! Проверьте пути:")
    for path in possible_paths:
        print(f"   - {path}")
    return None


@pytest.fixture(scope="function")
def driver():
    # Находим драйвер
    driver_path = find_chromedriver()
    if not driver_path:
        raise Exception("ChromeDriver не найден! Скачайте и поместите в C:\\chromedriver\\")
    
    options = Options()
    if settings.HEADLESS:
        options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    service = Service(executable_path=driver_path)
    driver = webdriver.Chrome(service=service, options=options)
    
    driver.implicitly_wait(settings.IMPLICIT_WAIT)
    driver.set_page_load_timeout(settings.PAGE_LOAD_TIMEOUT)
    driver.set_script_timeout(settings.PAGE_LOAD_TIMEOUT)

    yield driver

    driver.quit()


@pytest.fixture(scope="session")
def api_session():
    import requests
    session = requests.Session()
    session.headers.update({
        "Content-Type": "application/json",
        "Accept": "application/json"
    })
    if settings.API_KEY:
        session.headers.update({
            "Authorization": f"Bearer {settings.API_KEY}"
        })
    return session


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "ui: mark test as UI test"
    )
    config.addinivalue_line(
        "markers", "api: mark test as API test"
    )