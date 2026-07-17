import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # YouGile
    BASE_URL = os.getenv("BASE_URL", "https://ru.yougile.com")
    API_URL = os.getenv("API_URL", "https://api.yougile.com/api-v2")

    # Credentials
    ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
    API_KEY = os.getenv("API_KEY")

    # TestIT
    TESTIT_URL = os.getenv("TESTIT_URL")
    TESTIT_TOKEN = os.getenv("TESTIT_TOKEN")
    TESTIT_PROJECT_ID = os.getenv("TESTIT_PROJECT_ID", "1")

    # Browser
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"
    IMPLICIT_WAIT = 20  # Увеличиваем с 10 до 20
    PAGE_LOAD_TIMEOUT = 60  # Увеличиваем с 30 до 60


settings = Settings()