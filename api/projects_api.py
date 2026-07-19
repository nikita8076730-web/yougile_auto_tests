from api.base_api import BaseAPI
import requests


class ProjectsAPI(BaseAPI):
    def create_project(self, name: str, description: str = None, users: list = None) -> requests.Response:
        data = {"title": name}
        if description:
            data["description"] = description
        if users:
            data["users"] = users
        return self._request("POST", "/projects", json=data)

    def get_project(self, project_id: str) -> requests.Response:
        return self._request("GET", f"/projects/{project_id}")

    def update_project(self, project_id: str, data: dict) -> requests.Response:
        return self._request("PUT", f"/projects/{project_id}", json=data)

    def delete_project(self, project_id: str) -> requests.Response:
        return self._request("DELETE", f"/projects/{project_id}")