from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


class LoginPage(BasePage):
    # Локаторы
    SIGN_IN_BUTTON = (By.XPATH, '//a[contains(@class, "sign-in-button") and contains(text(), "Войти")]')
    EMAIL_INPUT = (By.XPATH, '//input[@type="email"]')
    PASSWORD_INPUT = (By.XPATH, '//input[@type="password"]')
    LOGIN_SUBMIT = (By.XPATH, '//button[contains(text(), "Войти")]')

    def login(self, email: str, password: str) -> None:
        """
        Выполняет вход в систему.
        """
        print("\n" + "="*50)
        print("ШАГ 1: Нажимаем кнопку 'Войти' на главной странице")
        print("="*50)
        try:
            self.click(self.SIGN_IN_BUTTON)
            print("✅ Перешли на страницу логина")
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            self.driver.save_screenshot("debug_step1_failed.png")
            raise
        
        time.sleep(2)
        
        print("\n" + "="*50)
        print(f"ШАГ 2: Вводим email: {email}")
        print("="*50)
        try:
            self.send_keys(self.EMAIL_INPUT, email)
            print(f"✅ Ввели email: {email}")
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            self.driver.save_screenshot("debug_step2_failed.png")
            raise
        
        time.sleep(0.5)
        
        print("\n" + "="*50)
        print("ШАГ 3: Вводим пароль и отправляем форму через Enter")
        print("="*50)
        try:
            # Находим поле пароля
            password_field = self.find_element(self.PASSWORD_INPUT)
            print("✅ Поле пароля найдено")
            
            # Вводим пароль
            password_field.send_keys(password)
            print("✅ Ввели пароль")
            
            time.sleep(0.5)
            
            # ===== ГЛАВНОЕ ИЗМЕНЕНИЕ =====
            # Отправляем форму через нажатие Enter на поле пароля
            print("🔄 Отправляем форму через Enter...")
            password_field.send_keys(Keys.RETURN)
            print("✅ Отправили форму через Enter")
            
        except Exception as e:
            print(f"❌ Ошибка при вводе пароля: {e}")
            self.driver.save_screenshot("debug_step3_failed.png")
            raise
        
        print("\n" + "="*50)
        print("ШАГ 4: Ожидаем переход")
        print("="*50)
        
        # Даем время на обработку запроса
        time.sleep(3)
        
        current_url = self.driver.current_url
        print(f"ℹ️ Текущий URL: {current_url}")
        
        # Если мы всё ещё на странице логина — проверяем ошибку
        if "login" in current_url.lower() or "signin" in current_url.lower():
            print("❌ Мы всё ещё на странице логина!")
            
            # Проверяем сообщение об ошибке
            try:
                error = self.find_element((By.XPATH, '//*[contains(text(), "Неверный")]'), timeout=2)
                print(f"❌ Сообщение об ошибке: {error.text}")
            except:
                print("❌ Сообщение об ошибке не найдено")
            
            # Пробуем еще раз через кнопку
            print("🔄 Пробуем нажать кнопку 'Войти'...")
            try:
                self.click(self.LOGIN_SUBMIT)
                print("✅ Нажали кнопку 'Войти'")
                time.sleep(3)
                current_url = self.driver.current_url
                print(f"ℹ️ Текущий URL после нажатия кнопки: {current_url}")
            except:
                print("❌ Кнопка не сработала")
            
            if "login" in current_url.lower() or "signin" in current_url.lower():
                self.driver.save_screenshot("debug_login_failed.png")
                raise Exception("Не удалось войти в систему: проверьте логин и пароль")
        
        print("✅ Успешно вошли в систему!")
        print(f"✅ Текущий URL: {current_url}")
        
        print("\n" + "="*50)
        print("✅ ВХОД ВЫПОЛНЕН УСПЕШНО!")
        print("="*50)