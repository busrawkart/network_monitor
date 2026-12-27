
from datetime import timedelta

from app import db
from app.models import (
    DetectionRule,
    SecurityEvent,
    SecurityStatus,
    SystemLog
)


def analyze_log(log):
    """
    Evaluate an incoming system log against enabled detection rules.
    """

    rules = (
        DetectionRule.query
        .filter_by(is_enabled=True)
        .all()
    )

    for rule in rules:
        config = rule.rule_config or {}
        rule_type = rule.rule_type.type_name

        if rule_type == "Threshold":
            if config.get("event_id") == log.event_id:
                if config.get("group_by") == "account_name":
                    detect_brute_force(log, rule)

        elif rule_type == "EventLog":
            mode = config.get("mode")

            if mode == "single_event":
                detect_single_event(log, rule)

            elif mode == "sequence":
                detect_login_after_failures(log, rule)


def create_security_event(log, rule, title, description):
    """
    Create a security event if it does not already exist.
    """

    existing_event = SecurityEvent.query.filter_by(
        system_log_id=log.system_log_id,
        rule_id=rule.rule_id
    ).first()

    if existing_event:
        return

    new_status = SecurityStatus.query.filter_by(
        status_name="New"
    ).first()

    if not new_status:
        return

    security_event = SecurityEvent(
        agent_id=log.agent_id,
        system_log_id=log.system_log_id,
        title=title,
        description=description,
        severity_id=rule.severity_id,
        rule_id=rule.rule_id,
        sec_status_id=new_status.sec_status_id
    )

    db.session.add(security_event)
    db.session.commit()


def detect_brute_force(log, rule):
    """
    Detect repeated failed login attempts for the same account.
    """

    if not log.account_name:
        return

    if not rule.threshold or not rule.time_window_seconds:
        return

    window_start = log.ev_timestamp - timedelta(
        seconds=rule.time_window_seconds
    )

    failed_attempts = (
        SystemLog.query
        .filter(
            SystemLog.agent_id == log.agent_id,
            SystemLog.event_id == log.event_id,
            SystemLog.account_name == log.account_name,
            SystemLog.ev_timestamp >= window_start,
            SystemLog.ev_timestamp <= log.ev_timestamp
        )
        .count()
    )

    if failed_attempts != int(rule.threshold):
        return

    create_security_event(
        log,
        rule,
        f"Brute Force Detection: {log.account_name}",
        (
            f"{failed_attempts} failed login attempts detected "
            f"for account {log.account_name} within "
            f"{rule.time_window_seconds} seconds."
        )
    )


def detect_single_event(log, rule):
    """
    Detect security events based on individual Windows Event IDs.
    """

    config = rule.rule_config or {}
    event_ids = config.get("event_ids", [])

    if log.event_id not in event_ids:
        return

    description = (
        rule.description
        or f"Security event {log.event_id} detected."
    )

    create_security_event(
        log,
        rule,
        rule.rule_name,
        description
    )


def detect_login_after_failures(log, rule):
    """
    Detect a successful login after previous failed login attempts.
    """

    config = rule.rule_config or {}

    if log.event_id != config.get("success_event_id"):
        return

    if not log.account_name:
        return

    failure_event_id = config.get("failure_event_id")
    time_window = config.get("time_window_seconds", 300)

    window_start = log.ev_timestamp - timedelta(
        seconds=time_window
    )

    failed_attempts = (
        SystemLog.query
        .filter(
            SystemLog.agent_id == log.agent_id,
            SystemLog.event_id == failure_event_id,
            SystemLog.account_name == log.account_name,
            SystemLog.ev_timestamp >= window_start,
            SystemLog.ev_timestamp < log.ev_timestamp
        )
        .count()
    )

    if failed_attempts == 0:
        return

    create_security_event(
        log,
        rule,
        f"Successful Login After Failures: {log.account_name}",
        (
            f"A successful login was detected for account "
            f"{log.account_name} after {failed_attempts} failed "
            f"login attempt(s) within {time_window} seconds."
        )
    )
