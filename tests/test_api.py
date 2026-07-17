import allure
import pytest
from api.projects_api import ProjectsAPI
from api.testit_api import TestITAPI
from config.test_data import TestData
from config.settings import settings


@allure.epic("API Тестирование")
@allure.feature("Управление проектами")
@pytest.mark.api
class TestProjectsAPI:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.api = ProjectsAPI()
        self.testit = TestITAPI()
        self.project_id = None

    @allure.story("Создание проекта")
    @allure.title("Создание проекта с валидными данными (201)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_1_create_project_success(self):
        with allure.step("Отправка POST запроса на создание проекта"):
            response = self.api.create_project(
                name=TestData.PROJECT_NAME,
                description=TestData.PROJECT_DESC
            )
        with allure.step("Проверка статус-кода 201"):
            assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
        with allure.step("Проверка наличия ID в ответе"):
            data = response.json()
            assert "id" in data, "В ответе нет ID проекта"
            self.project_id = data["id"]
        self.testit.send_test_result(101, "PASS")

    @allure.story("Получение проекта")
    @allure.title("Получение проекта по ID (200)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_2_get_project_by_id(self):
        with allure.step("Создание проекта для получения ID"):
            create_resp = self.api.create_project(name="TestForGet")
            assert create_resp.status_code == 201
            project_id = create_resp.json()["id"]

        with allure.step("Отправка GET запроса на получение проекта"):
            response = self.api.get_project(project_id)

        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200
        with allure.step("Проверка данных проекта"):
            data = response.json()
            assert data["id"] == project_id
            assert data["name"] == "TestForGet"
        self.testit.send_test_result(102, "PASS")

    @allure.story("Обновление проекта")
    @allure.title("Обновление проекта (200)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_3_update_project_success(self):
        with allure.step("Создание проекта для обновления"):
            create_resp = self.api.create_project(name="OldName")
            assert create_resp.status_code == 201
            project_id = create_resp.json()["id"]

        with allure.step("Отправка PUT запроса на обновление"):
            update_data = {"name": "NewName", "description": "Updated desc"}
            response = self.api.update_project(project_id, update_data)

        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200
        with allure.step("Проверка обновленных данных"):
            data = response.json()
            assert data["name"] == "NewName"
            assert data["description"] == "Updated desc"
        self.testit.send_test_result(103, "PASS")

    @allure.story("Негативные сценарии")
    @allure.title("Создание проекта без токена (401)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_4_create_project_unauthorized(self):
        with allure.step("Удаление токена авторизации"):
            self.api.session.headers.pop("Authorization", None)

        with allure.step("Отправка запроса без токена"):
            response = self.api.create_project(name="ShouldFail")

        with allure.step("Проверка статус-кода 401"):
            assert response.status_code == 401, "Ожидался 401 Unauthorized"

        with allure.step("Восстановление токена"):
            self.api.session.headers.update({"Authorization": f"Bearer {settings.API_KEY}"})
        self.testit.send_test_result(104, "PASS")

    @allure.story("Негативные сценарии")
    @allure.title("Создание проекта с невалидным токеном (403)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_5_create_project_invalid_token(self):
        with allure.step("Замена токена на невалидный"):
            old_token = self.api.session.headers.get("Authorization")
            self.api.session.headers.update({"Authorization": "Bearer invalid_token_123"})

        with allure.step("Отправка запроса с невалидным токеном"):
            response = self.api.create_project(name="ShouldFail")

        with allure.step("Проверка статус-кода 403"):
            assert response.status_code == 403, "Ожидался 403 Forbidden"

        with allure.step("Восстановление токена"):
            self.api.session.headers.update({"Authorization": old_token})
        self.testit.send_test_result(105, "PASS")

    @allure.story("Негативные сценарии")
    @allure.title("Запрос несуществующего проекта (404)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_6_get_nonexistent_project(self):
        fake_id = "00000000-0000-0000-0000-000000000000"
        with allure.step(f"Отправка GET запроса с несуществующим ID {fake_id}"):
            response = self.api.get_project(fake_id)

        with allure.step("Проверка статус-кода 404"):
            assert response.status_code == 404, "Ожидался 404 Not Found"
        self.testit.send_test_result(106, "PASS")
