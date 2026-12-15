import requests
from PyQt5.QtWidgets import QMessageBox

BASE_URL = "http://127.0.0.1:5000/api"


def call_api(parent, path, payload=None):
    """GET when payload is None, POST otherwise. Returns the JSON dict, or None after showing the error."""
    try:
        response = requests.request("GET" if payload is None else "POST", f"{BASE_URL}/{path}", json=payload, timeout=10)
        data = response.json()
        if response.ok and "error" not in data:
            return data
        error = data.get("error", f"HTTP {response.status_code}")
    except (requests.RequestException, ValueError) as e:
        error = f"Error while calling API: {e}"
    QMessageBox.warning(parent, "Error", error)


def show_info(parent, text):
    QMessageBox.information(parent, "Info", text)
