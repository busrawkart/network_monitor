
from app import db


class Role(db.Model):
    __tablename__ = "roles"

    role_id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(50), unique=True, nullable=False)


class Architecture(db.Model):
    __tablename__ = "architectures"

    arch_id = db.Column(db.Integer, primary_key=True)
    arch_name = db.Column(db.String(30), unique=True, nullable=False)


class AgentStatusType(db.Model):
    __tablename__ = "ag_statuses"

    ag_status_id = db.Column(db.Integer, primary_key=True)
    status_name = db.Column(db.String(30), unique=True, nullable=False)
    description = db.Column(db.Text)


class EventType(db.Model):
    __tablename__ = "event_types"

    event_type_id = db.Column(db.Integer, primary_key=True)
    event_type_name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.Text)


class NetworkStatus(db.Model):
    __tablename__ = "net_statuses"

    net_status_id = db.Column(db.Integer, primary_key=True)
    status_name = db.Column(db.String(30), unique=True, nullable=False)
    description = db.Column(db.Text)


class Protocol(db.Model):
    __tablename__ = "protocols"

    protocol_id = db.Column(db.Integer, primary_key=True)
    protocol_name = db.Column(db.String(20), unique=True, nullable=False)


class ConnectionStatus(db.Model):
    __tablename__ = "con_statuses"

    con_status_id = db.Column(db.Integer, primary_key=True)
    status_name = db.Column(db.String(30), unique=True, nullable=False)
    description = db.Column(db.Text)


class RuleType(db.Model):
    __tablename__ = "rule_types"

    rule_type_id = db.Column(db.Integer, primary_key=True)
    type_name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.Text)


class Severity(db.Model):
    __tablename__ = "severities"

    severity_id = db.Column(db.Integer, primary_key=True)
    severity_name = db.Column(db.String(30), unique=True, nullable=False)
    severity_level = db.Column(db.Integer, unique=True, nullable=False)


class SecurityStatus(db.Model):
    __tablename__ = "sec_statuses"

    sec_status_id = db.Column(db.Integer, primary_key=True)
    status_name = db.Column(db.String(30), unique=True, nullable=False)
    description = db.Column(db.Text)


class Action(db.Model):
    __tablename__ = "actions"

    action_id = db.Column(db.Integer, primary_key=True)
    action_name = db.Column(db.String(50), unique=True, nullable=False)
