import requests
from config.settings import settings


class TestITAPI:
    def __init__(self):
        self.base_url = settings.TESTIT_URL
        self.token = settings.TESTIT_TOKEN
        self.project_id = settings.TESTIT_PROJECT_ID
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        })

    def send_test_result(self, test_case_id: int, status: str, message: str = None) -> None:
        """Send test result to TestIT"""
        data = {
            "projectId": self.project_id,
            "testCaseId": test_case_id,
            "status": status,
            "message": message or ""
        }
        try:
            response = self.session.post(
                f"{self.base_url}/api/v2/testresults",
                json=data
            )
            if response.status_code not in [200, 201]:
                print(f"Failed to send result to TestIT: {response.status_code}")
        except Exception as e:
            print(f"Error sending to TestIT: {e}")

    def update_test_run(self, test_run_id: str, status: str) -> None:
        """Update test run status"""
        data = {"status": status}
        try:
            response = self.session.put(
                f"{self.base_url}/api/v2/testruns/{test_run_id}",
                json=data
            )
        except Exception as e:
            print(f"Error updating test run: {e}")