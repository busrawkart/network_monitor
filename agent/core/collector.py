
import win32evtlog

ALLOWED_CHANNELS = {"Security", "System", "Application"}


def collect_events(channel, max_events=20):
    if channel not in ALLOWED_CHANNELS:
        raise ValueError("Unsupported event log channel")

    if not 1 <= max_events <= 100:
        raise ValueError("max_events must be between 1 and 100")

    query_handle = None
    events = []

    try:
        flags = (
            win32evtlog.EvtQueryChannelPath
            | win32evtlog.EvtQueryReverseDirection
        )

        query_handle = win32evtlog.EvtQuery(
            channel,
            flags,
            "*"
        )

        event_handles = win32evtlog.EvtNext(
            query_handle,
            max_events,
            1000
        )

        for event_handle in event_handles:
            try:
                event_xml = win32evtlog.EvtRender(
                    event_handle,
                    win32evtlog.EvtRenderEventXml
                )
                events.append(event_xml)
            finally:
                event_handle.Close()

        return events

    finally:
        if query_handle is not None:
            query_handle.Close()
