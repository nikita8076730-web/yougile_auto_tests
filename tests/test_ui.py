import allure
import pytest
import time
from pages.login_page import LoginPage
from pages.projects_page import ProjectsPage
from pages.board_page import BoardPage
from config.settings import settings
from config.test_data import TestData


@allure.epic("UI Тестирование")
@allure.feature("Работа с проектами и задачами")
@pytest.mark.ui
class TestUIYouGile:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.login_page = LoginPage(driver)
        self.projects_page = ProjectsPage(driver)
        self.board_page = BoardPage(driver)
        self.driver.get(settings.BASE_URL)
        time.sleep(2)  # Даем время на загрузку страницы

    @allure.story("Авторизация")
    @allure.title("Успешный вход в систему и переход к проектам")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_ui_1_login_and_navigate_to_projects(self):
        with allure.step("Открытие страницы логина"):
            self.driver.get(settings.BASE_URL)
            time.sleep(2)

        with allure.step("Ввод email и пароля"):
            self.login_page.login(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)

        with allure.step("Проверка перехода на страницу проектов"):
            assert "projects" in self.driver.current_url.lower() or "/team" in self.driver.current_url

    @allure.story("Создание проекта")
    @allure.title("Создание нового проекта через интерфейс")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_ui_2_create_project(self):
        with allure.step("Авторизация в системе"):
            self.login_page.login(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)

        with allure.step(f"Создание проекта с именем '{TestData.PROJECT_NAME}'"):
            self.projects_page.create_project(TestData.PROJECT_NAME, TestData.PROJECT_DESC)

        with allure.step(f"Проверка наличия проекта '{TestData.PROJECT_NAME}' в списке"):
            assert self.projects_page.is_project_present(TestData.PROJECT_NAME), "Проект не найден в списке"

    @allure.story("Управление задачами")
    @allure.title("Создание задачи на доске проекта")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_ui_3_create_task(self):
        with allure.step("Авторизация в системе"):
            self.login_page.login(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)

        with allure.step(f"Открытие проекта '{TestData.PROJECT_NAME}'"):
            self.projects_page.open_project(TestData.PROJECT_NAME)
            time.sleep(2)

        with allure.step(f"Создание задачи с именем '{TestData.TASK_NAME}'"):
            self.board_page.create_task(TestData.TASK_NAME)

        with allure.step(f"Проверка наличия задачи '{TestData.TASK_NAME}' на доске"):
            assert self.board_page.is_task_present(TestData.TASK_NAME), "Задача не найдена на доске"

    @allure.story("Управление задачами")
    @allure.title("Перемещение задачи между колонками (Drag & Drop)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_ui_4_move_task_between_columns(self):
        with allure.step("Авторизация в системе"):
            self.login_page.login(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)

        with allure.step(f"Открытие проекта '{TestData.PROJECT_NAME}'"):
            self.projects_page.open_project(TestData.PROJECT_NAME)
            time.sleep(2)

        with allure.step("Получение текущей колонки задачи"):
            task_before = self.board_page.get_task_column(TestData.TASK_NAME)

        with allure.step("Перемещение задачи в колонку 2"):
            self.board_page.drag_and_drop_task(TestData.TASK_NAME, column_index=2)
            time.sleep(2)

        with allure.step("Получение новой колонки задачи"):
            task_after = self.board_page.get_task_column(TestData.TASK_NAME)

        with allure.step("Проверка изменения колонки"):
            assert task_before != task_after, "Задача не переместилась в другую колонку"

    @allure.story("Работа с комментариями")
    @allure.title("Добавление комментария к задаче")
    @allure.severity(allure.severity_level.NORMAL)
    def test_ui_5_add_comment_to_task(self):
        with allure.step("Авторизация в системе"):
            self.login_page.login(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD)

        with allure.step(f"Открытие проекта '{TestData.PROJECT_NAME}'"):
            self.projects_page.open_project(TestData.PROJECT_NAME)
            time.sleep(2)

        with allure.step(f"Открытие задачи '{TestData.TASK_NAME}'"):
            self.board_page.open_task(TestData.TASK_NAME)
            time.sleep(1)

        with allure.step(f"Добавление комментария '{TestData.COMMENT_TEXT}'"):
            self.board_page.add_comment(TestData.COMMENT_TEXT)
            time.sleep(1)

        with allure.step(f"Проверка наличия комментария '{TestData.COMMENT_TEXT}'"):
            assert self.board_page.is_comment_present(TestData.COMMENT_TEXT), "Комментарий не отображается"