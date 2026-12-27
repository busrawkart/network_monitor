
import xml.etree.ElementTree as ET


EVENT_NAMESPACE = {
    "e": "http://schemas.microsoft.com/win/2004/08/events/event"
}


def _to_int(value):
    if value is None or value == "":
        return None

    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def _add_event_data(data, key, value):
    if key in data:
        if not isinstance(data[key], list):
            data[key] = [data[key]]
        data[key].append(value)
    else:
        data[key] = value


def normalize_event(event_xml):
    try:
        root = ET.fromstring(event_xml)
    except ET.ParseError as error:
        raise ValueError("Invalid Windows Event XML") from error

    system = root.find("e:System", EVENT_NAMESPACE)

    if system is None:
        raise ValueError("Event XML does not contain System element")

    provider = system.find("e:Provider", EVENT_NAMESPACE)
    event_id_element = system.find("e:EventID", EVENT_NAMESPACE)
    level_element = system.find("e:Level", EVENT_NAMESPACE)
    time_element = system.find("e:TimeCreated", EVENT_NAMESPACE)
    record_element = system.find("e:EventRecordID", EVENT_NAMESPACE)
    channel_element = system.find("e:Channel", EVENT_NAMESPACE)
    computer_element = system.find("e:Computer", EVENT_NAMESPACE)
    security_element = system.find("e:Security", EVENT_NAMESPACE)
    execution_element = system.find("e:Execution", EVENT_NAMESPACE)

    event_timestamp = (
        time_element.get("SystemTime")
        if time_element is not None
        else None
    )

    if not event_timestamp:
        raise ValueError("Event timestamp is missing")

    event_data = {}

    event_data_element = root.find("e:EventData", EVENT_NAMESPACE)

    if event_data_element is not None:
        unnamed_count = 0

        for item in event_data_element.findall("e:Data", EVENT_NAMESPACE):
            key = item.get("Name")

            if not key:
                unnamed_count += 1
                key = f"Data_{unnamed_count}"

            _add_event_data(event_data, key, item.text or "")

    user_data_element = root.find("e:UserData", EVENT_NAMESPACE)

    user_data = (
        ET.tostring(user_data_element, encoding="unicode")
        if user_data_element is not None
        else None
    )

    provider_name = (
        provider.get("Name")
        if provider is not None
        else None
    )

    account_name = None

    for key in ("TargetUserName", "SubjectUserName", "AccountName"):
        for data_key, value in event_data.items():
            if data_key.lower() == key.lower():
                account_name = value[0] if isinstance(value, list) else value
                break

        if account_name:
            break

    raw_data = {
        "event_data": event_data,
        "user_data": user_data,
        "user_sid": (
            security_element.get("UserID")
            if security_element is not None
            else None
        ),
        "execution": (
            execution_element.attrib
            if execution_element is not None
            else {}
        )
    }

    return {
        "event_id": _to_int(
            event_id_element.text if event_id_element is not None else None
        ),
        "event_timestamp": event_timestamp,
        "source": provider_name,
        "account_name": account_name,
        "description": None,
        "raw_data": raw_data,
        "computer_name": (
            computer_element.text
            if computer_element is not None
            else None
        ),
        "channel": (
            channel_element.text
            if channel_element is not None
            else None
        ),
        "provider_name": provider_name,
        "record_id": _to_int(
            record_element.text if record_element is not None else None
        ),
        "level": _to_int(
            level_element.text if level_element is not None else None
        )
    }
