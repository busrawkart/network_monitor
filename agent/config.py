
import os

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:5000"
)

AGENT_ID = int(os.getenv("AGENT_ID", "1"))

AGENT_TOKEN = os.getenv("AGENT_TOKEN")

COLLECTION_INTERVAL = int(
    os.getenv("COLLECTION_INTERVAL", "30")
)

EVENT_CHANNELS = ["Security", "System", "Application"]

MAX_EVENTS_PER_CHANNEL = 20

REQUEST_TIMEOUT = 15
