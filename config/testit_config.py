from config.settings import settings


class TestITConfig:
    BASE_URL = settings.TESTIT_URL
    API_TOKEN = settings.TESTIT_TOKEN
    PROJECT_ID = settings.TESTIT_PROJECT_ID

    # Test case IDs in TestIT
    TEST_CASES = {
        "create_project": 101,
        "get_project": 102,
        "update_project": 103,
        "create_project_unauthorized": 104,
        "create_project_invalid_token": 105,
        "get_nonexistent_project": 106,
        "login": 201,
        "create_project_ui": 202,
        "create_task": 203,
        "move_task": 204,
        "add_comment": 205,
    }