from app import db
from sqlalchemy import Index, text


class Agent(db.Model):
    __tablename__ = "agents"

    __table_args__ = (
        Index("idx_agents_last_seen", "last_seen"),
    )

    agent_id = db.Column(db.Integer, primary_key=True)
    agent_name = db.Column(db.String(100), nullable=False)
    hostname = db.Column(db.String(255), nullable=False)
    machine_id = db.Column(db.Uuid, unique=True, nullable=False)
    os_name = db.Column(db.String(100), nullable=False)
    os_version = db.Column(db.String(100))
    arch_id = db.Column(
        db.Integer,
        db.ForeignKey("architectures.arch_id"),
        nullable=False
    )

    architecture = db.relationship(
        "Architecture",
        back_populates="agents"
    )

    system_logs = db.relationship(
        "SystemLog",
        back_populates="agent"
    )

    network_interfaces = db.relationship(
        "NetworkInterface",
        back_populates="agent"
    )

    network_connections = db.relationship(
        "NetworkConnection",
        back_populates="agent"
    )

    statuses = db.relationship(
        "AgentStatus",
        back_populates="agent"
    )

    configurations = db.relationship(
        "AgentConfiguration",
        back_populates="agent"
    )

    security_events = db.relationship(
        "SecurityEvent",
        back_populates="agent"
    )

    agent_version = db.Column(db.String(30))

    api_token_hash = db.Column(
        db.String(64),
        unique=True,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    last_seen = db.Column(db.DateTime(timezone=True))

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.text("true")
    )



class AgentStatus(db.Model):
    __tablename__ = "agent_status"

    __table_args__ = (
        Index(
            "idx_agent_status_agent_recorded",
            "agent_id",
            "recorded_at"
        ),
    )

    agent_status_id = db.Column(db.BigInteger, primary_key=True)

    agent_id = db.Column(
        db.Integer,
        db.ForeignKey("agents.agent_id", ondelete="CASCADE"),
        nullable=False
    )

    ag_status_id = db.Column(
        db.Integer,
        db.ForeignKey("ag_statuses.ag_status_id"),
        nullable=False
    )

    error_message = db.Column(db.Text)

    recorded_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    agent = db.relationship(
        "Agent",
        back_populates="statuses"
    )

    status_type = db.relationship(
        "AgentStatusType",
        back_populates="statuses"
    )


class AgentConfiguration(db.Model):
    __tablename__ = "agent_configurations"

    __table_args__ = (
        Index(
            "uq_agent_configurations_one_active",
            "agent_id",
            unique=True,
            postgresql_where=text("is_active = true")
        ),
    )

    configuration_id = db.Column(db.BigInteger, primary_key=True)

    agent_id = db.Column(
        db.Integer,
        db.ForeignKey("agents.agent_id", ondelete="CASCADE"),
        nullable=False
    )

    collection_interval = db.Column(db.Integer, nullable=False)

    collect_security_logs = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.text("true")
    )

    collect_system_logs = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.text("true")
    )

    collect_application_logs = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.text("true")
    )

    collect_network = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.text("true")
    )

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.text("true")
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    agent = db.relationship(
        "Agent",
        back_populates="configurations"
    )