from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time


class ProjectsPage(BasePage):
    # Локаторы для страницы проектов
    # ВАРИАНТ 1: через текст (самый распространенный)
    CREATE_PROJECT_BUTTON = (By.XPATH, '//span[contains(text(), "Добавить проект с задачами")]')
    
    # ВАРИАНТ 2: через кнопку (если это button)
    # CREATE_PROJECT_BUTTON = (By.XPATH, '//button[contains(text(), "Добавить проект")]')
    
    # ВАРИАНТ 3: через div с ролью button
    # CREATE_PROJECT_BUTTON = (By.XPATH, '//div[contains(@role, "button") and contains(text(), "Добавить проект")]')
    
    # ВАРИАНТ 4: через ссылку
    # CREATE_PROJECT_BUTTON = (By.XPATH, '//a[contains(text(), "Добавить проект")]')
    
    # ВАРИАНТ 5: через класс (универсальный поиск)
    # CREATE_PROJECT_BUTTON = (By.CSS_SELECTOR, '[class*="add-project"]')
    # CREATE_PROJECT_BUTTON = (By.CSS_SELECTOR, '[class*="create-project"]')
    
    # ВАРИАНТ 6: через атрибут data-testid (если есть)
    # CREATE_PROJECT_BUTTON = (By.CSS_SELECTOR, '[data-testid="add-project-button"]')
    
    # ВАРИАНТ 7: по тексту "Проект" в любом интерактивном элементе
    # CREATE_PROJECT_BUTTON = (By.XPATH, '//*[contains(text(), "Проект") and (contains(@role, "button") or @role="button")]')
    
    PROJECT_NAME_INPUT = (By.XPATH, '//input[@placeholder="Введите название проекта…"]')

    def click_create_project(self) -> None:
        """Нажимает кнопку создания проекта с несколькими попытками"""
        print("🔍 Ищем кнопку для создания проекта...")
        
        # Пробуем разные локаторы по очереди
        selectors = [
            # Основной локатор
            self.CREATE_PROJECT_BUTTON,
            # Кнопка
            (By.XPATH, '//button[contains(text(), "Добавить проект")]'),
            (By.XPATH, '//button[contains(text(), "Создать проект")]'),
            (By.XPATH, '//button[contains(text(), "Новый проект")]'),
            # Div с ролью button
            (By.XPATH, '//div[contains(@role, "button") and contains(text(), "Добавить проект")]'),
            (By.XPATH, '//div[contains(@role, "button") and contains(text(), "Создать проект")]'),
            # Ссылка
            (By.XPATH, '//a[contains(text(), "Добавить проект")]'),
            (By.XPATH, '//a[contains(text(), "Создать проект")]'),
            # Span
            (By.XPATH, '//span[contains(text(), "Добавить проект")]'),
            (By.XPATH, '//span[contains(text(), "Создать проект")]'),
            # Универсальный поиск по тексту
            (By.XPATH, '//*[contains(text(), "Добавить проект") and (contains(@role, "button") or @role="button")]'),
            (By.XPATH, '//*[contains(text(), "Создать проект") and (contains(@role, "button") or @role="button")]'),
            # По классу
            (By.CSS_SELECTOR, '[class*="add-project"]'),
            (By.CSS_SELECTOR, '[class*="create-project"]'),
            (By.CSS_SELECTOR, '[class*="new-project"]'),
        ]
        
        for i, selector in enumerate(selectors, 1):
            try:
                print(f"🔄 Попытка {i}: пробуем локатор {selector}")
                self.click(selector)
                print(f"✅ Нажали кнопку по локатору {i}")
                return
            except Exception as e:
                print(f"⚠️ Локатор {i} не сработал: {e}")
                continue
        
        # Если ничего не сработало
        print("❌ Не удалось найти кнопку создания проекта!")
        self.driver.save_screenshot("debug_create_project_button_failed.png")
        
        # Выводим HTML страницы для отладки
        print("📄 HTML страницы (первые 1000 символов):")
        print(self.driver.page_source[:1000])
        
        raise Exception("Кнопка создания проекта не найдена")

    def enter_project_name(self, name: str) -> None:
        """Вводит название проекта"""
        print(f"🔍 Ищем поле для ввода названия проекта...")
        self.send_keys(self.PROJECT_NAME_INPUT, name)
        print(f"✅ Ввели название проекта: {name}")

    def create_project(self, name: str, description: str = None) -> None:
        """Создает новый проект"""
        # Ждем загрузки страницы
        time.sleep(2)
        
        self.click_create_project()
        time.sleep(2)  # Даем время на открытие модального окна
        
        self.enter_project_name(name)
        time.sleep(0.5)
        
        # Нажимаем кнопку "Создать" или "Добавить"
        try:
            self.click((By.XPATH, '//button[contains(text(), "Создать") or contains(text(), "Добавить")]'))
            print("✅ Нажали кнопку создания")
        except:
            try:
                self.click((By.XPATH, '//div[contains(@role, "button") and (contains(text(), "Создать") or contains(text(), "Добавить"))]'))
                print("✅ Нажали кнопку создания (альтернативная)")
            except:
                # Если кнопка не найдена, пробуем нажать Enter
                try:
                    name_input = self.find_element(self.PROJECT_NAME_INPUT)
                    name_input.send_keys(Keys.RETURN)
                    print("✅ Отправили форму через Enter")
                except:
                    print("❌ Не удалось создать проект")
                    raise
        
        time.sleep(2)

    def is_project_present(self, name: str) -> bool:
        """Проверяет наличие проекта в списке"""
        try:
            project_locator = (By.XPATH, f'//*[contains(text(), "{name}")]')
            self.find_element(project_locator, timeout=5)
            print(f"✅ Проект '{name}' найден")
            return True
        except:
            print(f"❌ Проект '{name}' не найден")
            return False

    def open_project(self, name: str) -> None:
        """Открывает проект по названию"""
        project_locator = (By.XPATH, f'//*[contains(text(), "{name}")]')
        self.click(project_locator)
        print(f"✅ Открыли проект '{name}'")