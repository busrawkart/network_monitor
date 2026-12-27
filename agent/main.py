
import time
import logging

from core.collector import collect_events
from core.normalizer import normalize_event
from core.network_collector import collect_connections

from services.api_client import send_log, send_connections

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
    # Collect Windows Event Logs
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

    # Collect and send network connections
    try:
        connections = collect_connections()

        result = send_connections(connections)

        logging.info(
            "Network connections processed: %s created, %s updated",
            result.get("created"),
            result.get("updated")
        )

    except Exception:
        logging.exception(
            "Failed to collect or send network connections"
        )


def run_agent():
    logging.info("Network Monitor Agent started")

    cycle = 0

    while True:
        cycle += 1
        logging.info("Starting collection cycle %s", cycle)

        try:
            run_once()

        except Exception:
            logging.exception(
                "Unexpected error during agent execution"
            )

        logging.info(
            "Collection cycle %s completed. Waiting %s seconds.",
            cycle,
            COLLECTION_INTERVAL
        )

        try:
            time.sleep(COLLECTION_INTERVAL)

        except KeyboardInterrupt:
            logging.info("Network Monitor Agent stopped")
            break

if __name__ == "__main__":
    run_agent()
