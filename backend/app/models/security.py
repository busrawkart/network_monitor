
from app import db
from sqlalchemy.dialects.postgresql import JSONB, INET
from sqlalchemy import Index

class DetectionRule(db.Model):
    __tablename__ = "detection_rules"

    rule_id = db.Column(db.Integer, primary_key=True)
    rule_name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)

    rule_type_id = db.Column(
        db.Integer,
        db.ForeignKey("rule_types.rule_type_id"),
        nullable=False
    )

    severity_id = db.Column(
        db.Integer,
        db.ForeignKey("severities.severity_id"),
        nullable=False
    )

    threshold = db.Column(db.Numeric(10, 2))
    time_window_seconds = db.Column(db.Integer)
    rule_config = db.Column(JSONB)

    is_enabled = db.Column(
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

    rule_type = db.relationship(
        "RuleType",
        back_populates="rules"
    )

    severity = db.relationship(
        "Severity",
        back_populates="detection_rules"
    )

    security_events = db.relationship(
        "SecurityEvent",
        back_populates="rule"
    )

class SecurityEvent(db.Model):
    __tablename__ = "security_events"

    __table_args__ = (
        Index(
            "idx_security_events_agent_detected",
            "agent_id",
            "detected_at"
        ),
        Index(
            "idx_security_events_status",
            "sec_status_id"
        ),
    )

    security_id = db.Column(db.BigInteger, primary_key=True)

    agent_id = db.Column(
        db.Integer,
        db.ForeignKey("agents.agent_id", ondelete="CASCADE"),
        nullable=False
    )

    system_log_id = db.Column(
        db.BigInteger,
        db.ForeignKey("system_logs.system_log_id", ondelete="SET NULL")
    )

    connection_id = db.Column(
        db.BigInteger,
        db.ForeignKey("network_connections.connection_id", ondelete="SET NULL")
    )

    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)

    severity_id = db.Column(
        db.Integer,
        db.ForeignKey("severities.severity_id"),
        nullable=False
    )

    rule_id = db.Column(
        db.Integer,
        db.ForeignKey("detection_rules.rule_id", ondelete="SET NULL")
    )

    sec_status_id = db.Column(
        db.Integer,
        db.ForeignKey("sec_statuses.sec_status_id"),
        nullable=False
    )

    detected_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    agent = db.relationship(
        "Agent",
        back_populates="security_events"
    )

    system_log = db.relationship(
        "SystemLog",
        back_populates="security_events"
    )

    connection = db.relationship(
        "NetworkConnection",
        back_populates="security_events"
    )

    severity = db.relationship(
        "Severity",
        back_populates="security_events"
    )

    rule = db.relationship(
        "DetectionRule",
        back_populates="security_events"
    )

    status = db.relationship(
        "SecurityStatus",
        back_populates="security_events"
    )


class AuditLog(db.Model):
    __tablename__ = "audit_logs"

    __table_args__ = (
        Index(
            "idx_audit_logs_user_time",
            "user_id",
            "timestamp"
        ),
    )

    audit_id = db.Column(db.BigInteger, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id", ondelete="SET NULL")
    )

    action_id = db.Column(
        db.Integer,
        db.ForeignKey("actions.action_id"),
        nullable=False
    )

    description = db.Column(db.Text)
    ip_address = db.Column(INET)

    timestamp = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    user = db.relationship(
        "User",
        back_populates="audit_logs"
    )

    action = db.relationship(
        "Action",
        back_populates="audit_logs"
    )
