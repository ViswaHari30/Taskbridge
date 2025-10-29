import requests


class TaskBridgeClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.token = None

    def login(self, username, password):
        url = f"{self.base_url}/auth/login"
        response = requests.post(url, json={"username": username, "password": password})
        response.raise_for_status()
        data = response.json()
        self.token = data.get("access_token")
        print("✅ Logged in successfully.")
        return self.token

    def create_task(self, title, description, status="Not started"):
        url = f"{self.base_url}/tasks"
        headers = {"Authorization": f"Bearer {self.token}"}
        payload = {"title": title, "description": description, "status": status}
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()

    def get_tasks(self):
        url = f"{self.base_url}/get_all_tasks"
        headers = {"Authorization": f"Bearer {self.token}"}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
