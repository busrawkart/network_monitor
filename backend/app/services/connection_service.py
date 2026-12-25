from app.models import NetworkConnection


def get_all_connections(limit=100):
    connections = (
        NetworkConnection.query
        .order_by(NetworkConnection.last_seen.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "connection_id": connection.connection_id,
            "agent_id": connection.agent_id,
            "interface_id": connection.interface_id,
            "local_ip": str(connection.local_ip),
            "local_port": connection.local_port,
            "remote_ip": (
                str(connection.remote_ip)
                if connection.remote_ip else None
            ),
            "remote_port": connection.remote_port,
            "protocol": (
                connection.protocol.protocol_name
                if connection.protocol else None
            ),
            "status": (
                connection.connection_status.status_name
                if connection.connection_status else None
            ),
            "direction": connection.direction,
            "first_seen": (
                connection.first_seen.isoformat()
                if connection.first_seen else None
            ),
            "last_seen": (
                connection.last_seen.isoformat()
                if connection.last_seen else None
            )
        }
        for connection in connections
    ]