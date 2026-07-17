from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging
import time

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator, timeout: int = 10):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element
        except TimeoutException:
            logger.error(f"Element not found: {locator}")
            raise

    def click(self, locator) -> None:
        from selenium.common.exceptions import ElementClickInterceptedException, ElementNotInteractableException
        
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5)
        
        try:
            element.click()
        except (ElementClickInterceptedException, ElementNotInteractableException):
            self.driver.execute_script("arguments[0].click();", element)

    def send_keys(self, locator, text: str) -> None:
        """
        Отправляет текст в поле ввода с гарантией активации поля.
        """
        print(f"🔍 Ищем элемент: {locator}")
        element = self.find_element(locator)
        print(f"✅ Элемент найден")
        
        # Прокручиваем к элементу
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.3)
        
        # ===== ГЛАВНОЕ ИЗМЕНЕНИЕ: активируем поле =====
        # 1. Кликаем по полю (активируем его)
        self.driver.execute_script("arguments[0].click();", element)
        time.sleep(0.3)
        
        # 2. Очищаем поле (чтобы старый текст не мешал)
        self.driver.execute_script("arguments[0].value = '';", element)
        time.sleep(0.2)
        
        # 3. Вводим текст посимвольно через JavaScript (гарантированно)
        # Это самый надежный способ, который работает даже если поле неактивно
        self.driver.execute_script("""
            var element = arguments[0];
            var value = arguments[1];
            
            // Устанавливаем значение
            element.value = value;
            
            // Триггерим события, чтобы страница поняла, что значение изменилось
            var event = new Event('input', { bubbles: true });
            element.dispatchEvent(event);
            
            var changeEvent = new Event('change', { bubbles: true });
            element.dispatchEvent(changeEvent);
        """, element, text)
        
        # 4. Дополнительно проверяем, что текст действительно ввелся
        time.sleep(0.3)
        entered_value = element.get_attribute('value')
        if entered_value != text:
            print(f"⚠️ Текст не совпадает! Было: '{entered_value}', Ожидалось: '{text}'")
            # Пробуем еще раз через обычный send_keys
            element.clear()
            element.send_keys(text)
        else:
            print(f"✅ Введен текст: {text}")

    def get_text(self, locator) -> str:
        element = self.find_element(locator)
        return element.text

    def wait_for_url(self, url_part: str, timeout: int = 15) -> None:
        try:
            self.wait.until(
                EC.url_contains(url_part)
            )
            current_url = self.driver.current_url
            print(f"✅ URL содержит '{url_part}': {current_url}")
        except TimeoutException:
            current_url = self.driver.current_url
            print(f"⚠️ Таймаут ожидания URL с '{url_part}'. Текущий URL: {current_url}")
            raise

    def wait_for_url_any(self, url_parts: list, timeout: int = 15) -> str:
        start_time = time.time()
        while time.time() - start_time < timeout:
            current_url = self.driver.current_url
            for part in url_parts:
                if part in current_url:
                    print(f"✅ URL содержит '{part}': {current_url}")
                    return part
            time.sleep(0.5)
        
        current_url = self.driver.current_url
        print(f"⚠️ Таймаут ожидания URL с любым из: {url_parts}. Текущий URL: {current_url}")
        raise TimeoutException(f"URL не содержит ни одного из: {url_parts}")