import requests
import time

def check_site_available(url: str, timeout: int = 10) -> bool:
    """Проверяет, доступен ли сайт"""
    try:
        response = requests.get(url, timeout=timeout)
        return response.status_code == 200
    except:
        return False

def wait_for_site(url: str, max_attempts: int = 3) -> bool:
    """Ожидает доступности сайта"""
    for attempt in range(max_attempts):
        if check_site_available(url):
            return True
        time.sleep(2)
    return False