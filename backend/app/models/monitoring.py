from app import db
from sqlalchemy.dialects.postgresql import INET, MACADDR, JSONB
from sqlalchemy import UniqueConstraint, Index, text


class SystemLog(db.Model):
    __tablename__ = "system_logs"

    __table_args__ = (
        Index(
            "idx_system_logs_agent_time",
            "agent_id",
            "ev_timestamp"
        ),
        Index(
            "idx_system_logs_channel",
            "channel"
        ),
        Index(
            "idx_system_logs_event_id",
            "event_id"
        ),
        Index(
            "uq_system_logs_agent_channel_record",
            "agent_id",
            "channel",
            "record_id",
            unique=True,
            postgresql_where=text(
                "record_id IS NOT NULL AND channel IS NOT NULL"
            )
        ),
    )

    system_log_id = db.Column(db.BigInteger, primary_key=True)

    agent_id = db.Column(
        db.Integer,
        db.ForeignKey("agents.agent_id", ondelete="CASCADE"),
        nullable=False
    )

    event_type_id = db.Column(
        db.Integer,
        db.ForeignKey("event_types.event_type_id")
    )

    event_id = db.Column(db.Integer, nullable=False)
    source = db.Column(db.String(255))
    ev_timestamp = db.Column(db.DateTime(timezone=True), nullable=False)
    account_name = db.Column(db.String(255))
    description = db.Column(db.Text)
    raw_data = db.Column(JSONB)
    computer_name = db.Column(db.String(255))
    channel = db.Column(db.String(100))
    provider_name = db.Column(db.String(255))
    record_id = db.Column(db.BigInteger)
    level = db.Column(db.Integer)

    ingested_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    agent = db.relationship(
        "Agent",
        back_populates="system_logs"
    )

    event_type = db.relationship(
        "EventType",
        back_populates="logs"
    )

    security_events = db.relationship(
        "SecurityEvent",
        back_populates="system_log"
    )

class NetworkInterface(db.Model):
    __tablename__ = "network_interfaces"

    __table_args__ = (
        UniqueConstraint(
            "agent_id",
            "interface_name",
            name="uq_network_interfaces_agent_name"
        ),
        Index(
            "idx_network_interfaces_agent",
            "agent_id"
        ),
    )

    interface_id = db.Column(db.Integer, primary_key=True)

    agent_id = db.Column(
        db.Integer,
        db.ForeignKey("agents.agent_id", ondelete="CASCADE"),
        nullable=False
    )

    interface_name = db.Column(db.String(100), nullable=False)
    mac_address = db.Column(MACADDR)
    ip_address = db.Column(INET)

    net_status_id = db.Column(
        db.Integer,
        db.ForeignKey("net_statuses.net_status_id")
    )

    last_updated = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    agent = db.relationship(
        "Agent",
        back_populates="network_interfaces"
    )

    network_status = db.relationship(
        "NetworkStatus",
        back_populates="interfaces"
    )

    connections = db.relationship(
        "NetworkConnection",
        back_populates="interface"
    )

class NetworkConnection(db.Model):
    __tablename__ = "network_connections"

    __table_args__ = (
        Index(
            "idx_network_connections_agent_time",
            "agent_id",
            "last_seen"
        ),
        Index(
            "idx_network_connections_remote_ip",
            "remote_ip"
        ),
    )

    connection_id = db.Column(db.BigInteger, primary_key=True)

    agent_id = db.Column(
        db.Integer,
        db.ForeignKey("agents.agent_id", ondelete="CASCADE"),
        nullable=False
    )

    interface_id = db.Column(
        db.Integer,
        db.ForeignKey("network_interfaces.interface_id", ondelete="SET NULL")
    )

    local_ip = db.Column(INET, nullable=False)
    local_port = db.Column(db.Integer)
    remote_ip = db.Column(INET)
    remote_port = db.Column(db.Integer)

    protocol_id = db.Column(
        db.Integer,
        db.ForeignKey("protocols.protocol_id"),
        nullable=False
    )

    con_status_id = db.Column(
        db.Integer,
        db.ForeignKey("con_statuses.con_status_id"),
        nullable=False
    )

    direction = db.Column(db.String(10), nullable=False)

    first_seen = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    last_seen = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    agent = db.relationship(
        "Agent",
        back_populates="network_connections"
    )

    interface = db.relationship(
        "NetworkInterface",
        back_populates="connections"
    )

    protocol = db.relationship(
        "Protocol",
        back_populates="connections"
    )

    connection_status = db.relationship(
        "ConnectionStatus",
        back_populates="connections"
    )

    security_events = db.relationship(
        "SecurityEvent",
        back_populates="connection"
    )