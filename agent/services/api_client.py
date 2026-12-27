
import requests

from config import API_BASE_URL, AGENT_TOKEN, REQUEST_TIMEOUT


def send_log(log_data):
    if not AGENT_TOKEN:
        raise RuntimeError("Agent token is not configured")

    url = f"{API_BASE_URL}/api/logs"

    headers = {
        "Authorization": f"Bearer {AGENT_TOKEN}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        url,
        json=log_data,
        headers=headers,
        timeout=REQUEST_TIMEOUT
    )

    if response.status_code == 409:
        return {
            "status": "duplicate",
            "message": "Event already exists"
        }

    response.raise_for_status()
    return response.json()


def verify_agent():
    if not AGENT_TOKEN:
        raise RuntimeError("Agent token is not configured")

    url = f"{API_BASE_URL}/api/agents/verify"

    headers = {
        "Authorization": f"Bearer {AGENT_TOKEN}"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    return response.json()


def send_connections(connections):
    if not AGENT_TOKEN:
        raise RuntimeError("Agent token is not configured")

    url = f"{API_BASE_URL}/api/connections"
    headers = {
        "Authorization": f"Bearer {AGENT_TOKEN}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        url,
        json={"connections": connections},
        headers=headers,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()
    return response.json()
