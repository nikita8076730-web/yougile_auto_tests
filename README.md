# YouGile Auto Tests

Автоматизация UI и API тестов для веб-приложения YouGile.

## Ссылка на финальный проект по ручному тестированию

[Отчет по ручному тестированию YouGile](https://sertory.yonote.ru/share/2af0ed04-aa30-4cad-b811-bf70d8db718b)

## Установка

1. Клонировать репозиторий:
```bash
git clone https://github.com/nikita8076730-web/yougile_auto_tests.git
cd yougile_auto_tests
```

2. Создать виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Установить зависимости:
```bash
pip install -r requirements.txt
```

4. Переименовать `.env.example` в `.env` (данные уже заполнены).

## Запуск тестов

### Только UI тесты:
```bash
pytest tests/test_ui.py -m ui
```

### Только API тесты:
```bash
pytest tests/test_api.py -m api
```

### Все тесты:
```bash
pytest
```

### С Allure отчетом:
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Запуск через Makefile

```bash
make test-ui      # Только UI тесты
make test-api     # Только API тесты
make test         # Все тесты
make test-all     # Все тесты с Allure отчетом
make lint         # Проверка кода линтером
make clean        # Очистка кэша
```

## Структура проекта

- `config/` - Настройки и конфигурации
- `pages/` - Page Object Model для UI тестов
- `api/` - API клиенты
- `tests/` - Тесты (UI и API)
- `utils/` - Вспомогательные функции

## Тесты

### API тесты (6 тестов):
1. Создание проекта с валидными данными (201)
2. Получение проекта по ID (200)
3. Обновление проекта (200)
4. Создание проекта без токена (401)
5. Создание проекта с невалидным токеном (403)
6. Запрос несуществующего проекта (404)

### UI тесты (5 тестов):
1. Авторизация и переход в раздел "Проекты"
2. Создание нового проекта
3. Создание задачи на доске
4. Перемещение задачи между колонками (Drag & Drop)
5. Добавление комментария к задаче

## Интеграция с TestIT

Результаты тестов автоматически отправляются в TestIT проект "TO DO list".

## Требования

- Python 3.8+
- Google Chrome
- Интернет-соединение