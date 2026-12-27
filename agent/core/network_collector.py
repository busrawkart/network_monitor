
import psutil


PROTOCOL_MAP = {
    "tcp": "TCP",
    "udp": "UDP"
}

STATUS_MAP = {
    "ESTABLISHED": "Established",
    "LISTEN": "Listening",
    "TIME_WAIT": "TimeWait",
    "CLOSE_WAIT": "CloseWait",
    "CLOSED": "Closed"
}


def collect_connections():
    """
    Collect active network connections from the local system.
    """

    connections = []

    for connection in psutil.net_connections(kind="inet"):
        if not connection.laddr:
            continue

        if connection.type == 1:
            protocol = PROTOCOL_MAP["tcp"]
        elif connection.type == 2:
            protocol = PROTOCOL_MAP["udp"]
        else:
            protocol = "Other"

        status = STATUS_MAP.get(
            connection.status,
            "Unknown"
        )

        local_ip = connection.laddr.ip
        local_port = connection.laddr.port

        remote_ip = (
            connection.raddr.ip
            if connection.raddr else None
        )

        remote_port = (
            connection.raddr.port
            if connection.raddr else None
        )
     
        if connection.status == "LISTEN":
            direction = "Listening"
        elif connection.raddr:
            direction = "Outgoing"
        else:
            direction = "Incoming"

        connections.append({
            "local_ip": local_ip,
            "local_port": local_port,
            "remote_ip": remote_ip,
            "remote_port": remote_port,
            "protocol": protocol,
            "status": status,
            "direction": direction
        })

    return connections
