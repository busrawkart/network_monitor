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


from datetime import datetime, timezone
from ipaddress import ip_address

from app import db
from app.models import (
    NetworkConnection,
    Protocol,
    ConnectionStatus,
    Agent
)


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


def save_connections(agent_id, connection_data):
    agent = db.session.get(Agent, agent_id)

    if agent is None or not agent.is_active:
        raise LookupError("Active agent not found")

    protocols = {
        item.protocol_name: item.protocol_id
        for item in Protocol.query.all()
    }

    statuses = {
        item.status_name: item.con_status_id
        for item in ConnectionStatus.query.all()
    }

    created = 0
    updated = 0
    now = datetime.now(timezone.utc)

    try:
        for item in connection_data:
            if not isinstance(item, dict):
                raise ValueError("Invalid connection data")

            local_ip = str(ip_address(item["local_ip"]))

            local_port = item.get("local_port")
            remote_ip = item.get("remote_ip")
            remote_port = item.get("remote_port")

            if local_port is not None:
                local_port = int(local_port)
                if not 0 <= local_port <= 65535:
                    raise ValueError("Invalid local port")

            if remote_ip is not None:
                remote_ip = str(ip_address(remote_ip))

            if remote_port is not None:
                remote_port = int(remote_port)
                if not 0 <= remote_port <= 65535:
                    raise ValueError("Invalid remote port")

            protocol_name = item.get("protocol")
            status_name = item.get("status")
            direction = item.get("direction")

            protocol_id = protocols.get(protocol_name)
            status_id = statuses.get(status_name)

            if protocol_id is None or status_id is None:
                raise ValueError("Unknown protocol or connection status")

            if direction not in {"Incoming", "Outgoing", "Listening"}:
                raise ValueError("Invalid connection direction")

            connection = NetworkConnection.query.filter_by(
                agent_id=agent_id,
                local_ip=local_ip,
                local_port=local_port,
                remote_ip=remote_ip,
                remote_port=remote_port,
                protocol_id=protocol_id
            ).first()

            if connection:
                connection.con_status_id = status_id
                connection.direction = direction
                connection.last_seen = now
                updated += 1

            else:
                connection = NetworkConnection(
                    agent_id=agent_id,
                    local_ip=local_ip,
                    local_port=local_port,
                    remote_ip=remote_ip,
                    remote_port=remote_port,
                    protocol_id=protocol_id,
                    con_status_id=status_id,
                    direction=direction,
                    first_seen=now,
                    last_seen=now
                )

                db.session.add(connection)
                created += 1

        agent.last_seen = now
        db.session.commit()

        return {
            "created": created,
            "updated": updated,
            "total": created + updated
        }

    except Exception:
        db.session.rollback()
        raise
