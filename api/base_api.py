import requests
from config.settings import settings


class BaseAPI:
    def __init__(self):
        self.base_url = settings.API_URL
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {settings.API_KEY}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, **kwargs)
        print(f"{method} {url} -> {response.status_code}")
        return response