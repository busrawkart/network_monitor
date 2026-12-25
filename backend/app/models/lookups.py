
from app import db


class Role(db.Model):
    __tablename__ = "roles"

    role_id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(50), unique=True, nullable=False)

    users = db.relationship(
        "User",
        back_populates="role"
    )


class Architecture(db.Model):
    __tablename__ = "architectures"

    arch_id = db.Column(db.Integer, primary_key=True)
    arch_name = db.Column(db.String(30), unique=True, nullable=False)

    agents = db.relationship(
        "Agent",
        back_populates="architecture"
    )

class AgentStatusType(db.Model):
    __tablename__ = "ag_statuses"

    ag_status_id = db.Column(db.Integer, primary_key=True)
    status_name = db.Column(db.String(30), unique=True, nullable=False)
    description = db.Column(db.Text)

    statuses = db.relationship(
        "AgentStatus",
        back_populates="status_type"
    )

class EventType(db.Model):
    __tablename__ = "event_types"

    event_type_id = db.Column(db.Integer, primary_key=True)
    event_type_name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.Text)

    logs = db.relationship(
        "SystemLog",
        back_populates="event_type"
    )


class NetworkStatus(db.Model):
    __tablename__ = "net_statuses"

    net_status_id = db.Column(db.Integer, primary_key=True)
    status_name = db.Column(db.String(30), unique=True, nullable=False)
    description = db.Column(db.Text)

    interfaces = db.relationship(
        "NetworkInterface",
        back_populates="network_status"
    )

class Protocol(db.Model):
    __tablename__ = "protocols"

    protocol_id = db.Column(db.Integer, primary_key=True)
    protocol_name = db.Column(db.String(20), unique=True, nullable=False)

    connections = db.relationship(
        "NetworkConnection",
        back_populates="protocol"
    )

class ConnectionStatus(db.Model):
    __tablename__ = "con_statuses"

    con_status_id = db.Column(db.Integer, primary_key=True)
    status_name = db.Column(db.String(30), unique=True, nullable=False)
    description = db.Column(db.Text)

    connections = db.relationship(
        "NetworkConnection",
        back_populates="connection_status"
    )

class RuleType(db.Model):
    __tablename__ = "rule_types"

    rule_type_id = db.Column(db.Integer, primary_key=True)
    type_name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.Text)

    rules = db.relationship(
        "DetectionRule",
        back_populates="rule_type"
    )

class Severity(db.Model):
    __tablename__ = "severities"

    severity_id = db.Column(db.Integer, primary_key=True)
    severity_name = db.Column(db.String(30), unique=True, nullable=False)
    severity_level = db.Column(db.Integer, unique=True, nullable=False)

    detection_rules = db.relationship(
        "DetectionRule",
        back_populates="severity"
    )

    security_events = db.relationship(
        "SecurityEvent",
        back_populates="severity"
    )

class SecurityStatus(db.Model):
    __tablename__ = "sec_statuses"

    sec_status_id = db.Column(db.Integer, primary_key=True)
    status_name = db.Column(db.String(30), unique=True, nullable=False)
    description = db.Column(db.Text)

    security_events = db.relationship(
        "SecurityEvent",
        back_populates="status"
    )

class Action(db.Model):
    __tablename__ = "actions"

    action_id = db.Column(db.Integer, primary_key=True)
    action_name = db.Column(db.String(50), unique=True, nullable=False)

    audit_logs = db.relationship(
        "AuditLog",
        back_populates="action"
    )