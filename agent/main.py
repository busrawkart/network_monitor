
import time
import logging

from core.collector import collect_events
from core.normalizer import normalize_event
from services.api_client import send_log
from config import (
    EVENT_CHANNELS,
    MAX_EVENTS_PER_CHANNEL,
    COLLECTION_INTERVAL
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_once():
    for channel in EVENT_CHANNELS:
        try:
            events = collect_events(
                channel,
                MAX_EVENTS_PER_CHANNEL
            )

            logging.info(
                "Collected %s events from %s",
                len(events),
                channel
            )

            for event_xml in events:
                try:
                    log_data = normalize_event(event_xml)
                    result = send_log(log_data)

                    logging.info(
                        "Log processing result: %s",
                        result.get("status")
                    )

                except Exception:
                    logging.exception(
                        "Failed to process or send an event"
                    )

        except Exception:
            logging.exception(
                "Failed to collect events from %s",
                channel
            )


def run_agent():
    logging.info("Network Monitor Agent started")

    try:
        while True:
            run_once()
            time.sleep(COLLECTION_INTERVAL)

    except KeyboardInterrupt:
        logging.info("Network Monitor Agent stopped")


if __name__ == "__main__":
    run_agent()
