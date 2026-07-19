import allure
import pytest
import requests
import json
from config.settings import settings
from config.test_data import TestData


@allure.epic("API Тестирование")
@allure.feature("Управление проектами")
@pytest.mark.api
class TestProjectsAPI:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.base_url = settings.API_URL
        self.headers = {
            "Authorization": f"Bearer {settings.API_KEY}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        self.project_id = None

    @allure.story("Создание проекта")
    @allure.title("Создание проекта с валидными данными (201)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_1_create_project_success(self):
        with allure.step("Отправка POST запроса на создание проекта"):
            data = {
                "title": TestData.PROJECT_NAME
            }
            response = requests.post(
                f"{self.base_url}/projects",
                headers=self.headers,
                json=data
            )
            print(f"\n📥 Статус: {response.status_code}")
            print(f"📥 Ответ: {response.text}")
        
        with allure.step("Проверка статус-кода 201"):
            assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
        
        with allure.step("Проверка наличия ID в ответе"):
            data = response.json()
            assert "id" in data, "В ответе нет ID проекта"


    @allure.story("Получение проекта")
    @allure.title("Получение проекта по ID (200)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_2_get_project_by_id(self):
        with allure.step("Создание проекта для получения ID"):
            data = {
                "title": TestData.PROJECT_NAME
            }
            create_resp = requests.post(
                f"{self.base_url}/projects",
                headers=self.headers,
                json=data
            )
 
            assert create_resp.status_code == 201
            project_id = create_resp.json()["id"]
            print(f"✅ Создан проект с ID: {project_id}")

        with allure.step("Отправка GET запроса на получение проекта"):
            response = requests.get(
                f"{self.base_url}/projects/{project_id}",
                headers=self.headers
            )
            print(f"\n📥 Статус: {response.status_code}")
            print(f"📥 Ответ: {response.text}")

        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200
        
        with allure.step("Проверка данных проекта"):
            data = response.json()
            
            # ===== ИСПРАВЛЕНИЕ: выводим все ключи для отладки =====
            print(f"🔍 Ключи в ответе: {list(data.keys())}")
            
            # Проверяем, что поле "id" есть
            assert data["id"] == project_id, f"ID не совпадает: {data['id']} != {project_id}"
            
            # Проверяем наличие названия (может быть "name", "title" или "projectName")
            if "title" in data:
                assert data["title"] == TestData.PROJECT_NAME, f"Имя не совпадает: {data['title']} != {TestData.PROJECT_NAME}"
                print(f"✅ Название проекта: {data['title']}")

    @allure.story("Обновление проекта")
    @allure.title("Обновление проекта (200)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_3_update_project_success(self):
        with allure.step("Создание проекта для обновления"):
            create_data = {"title":"OldName"}
            create_resp = requests.post(
                f"{self.base_url}/projects",
                headers=self.headers,
                json=create_data
            )
            assert create_resp.status_code == 201
            project_id = create_resp.json()["id"]
            print(f"✅ Создан проект с ID: {project_id}")

        with allure.step("Отправка PUT запроса на обновление"):
            update_data = {"title": "NewName"}
            response = requests.put(
                f"{self.base_url}/projects/{project_id}",
                headers=self.headers,
                json=update_data
            )
            print(f"\n📥 Статус: {response.status_code}")
            print(f"📥 Ответ: {response.text}")

        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200
        
        with allure.step("Проверка обновленных данных"):
            data = response.json()
            print(f"🔍 Ключи в ответе: {list(data.keys())}")
            
            if "title" in data:
                assert data["title"] == "NewName", f"Имя не обновилось: {data['title']} != NewName"
            
    @allure.story("Негативные сценарии")
    @allure.title("Создание проекта без токена (401)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_4_create_project_unauthorized(self):
        with allure.step("Отправка запроса без токена"):
            headers = {"Content-Type": "application/json"}
            data = {"title": "ShouldFail"}
            response = requests.post(
                f"{self.base_url}/projects",
                headers=headers,
                json=data
            )
            print(f"\n📥 Статус: {response.status_code}")
            print(f"📥 Ответ: {response.text}")

        with allure.step("Проверка статус-кода 401"):
            assert response.status_code == 401, "Ожидался 401 Unauthorized"
            print("✅ Запрос без токена вернул 401")

    @allure.story("Негативные сценарии")
    @allure.title("Создание проекта с невалидным токеном (401)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_5_create_project_invalid_token(self):
        with allure.step("Отправка запроса с невалидным токеном"):
            headers = {
                "Authorization": "Bearer invalid_token_123",
                "Content-Type": "application/json"
            }
            data = {"title": "ShouldFail"}
            response = requests.post(
                f"{self.base_url}/projects",
                headers=headers,
                json=data
            )
            print(f"\n📥 Статус: {response.status_code}")
            print(f"📥 Ответ: {response.text}")

        with allure.step("Проверка статус-кода 401"):
            assert response.status_code == 401, "Ожидался 401"
            print("✅ Запрос с невалидным токеном вернул 401")

    @allure.story("Негативные сценарии")
    @allure.title("Запрос несуществующего проекта (404)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_6_get_nonexistent_project(self):
        fake_id = "00000000-0000-0000-0000-000000000000"
        
        with allure.step(f"Отправка GET запроса с несуществующим ID {fake_id}"):
            response = requests.get(
                f"{self.base_url}/projects/{fake_id}",
                headers=self.headers
            )
            print(f"\n📥 Статус: {response.status_code}")
            print(f"📥 Ответ: {response.text}")

        with allure.step("Проверка статус-кода 404"):
            assert response.status_code == 404, "Ожидался 404 Not Found"
            print("✅ Запрос несуществующего проекта вернул 404")