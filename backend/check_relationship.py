from app import create_app
from app.models import (
    User,
    Agent,
    SystemLog,
    NetworkInterface,
    NetworkConnection,
    DetectionRule,
    SecurityEvent,
    AuditLog
)

app = create_app()

with app.app_context():

    print("USER - ROLE - SESSION RELATIONSHIP CHECK")

    user = User.query.filter_by(username="admin_test").first()

    if user:
        print("Username:", user.username)
        print("Role:", user.role.role_name)
        print("Session count:", len(user.sessions))

        for session in user.sessions:
            print("Session ID:", session.session_id)
    else:
        print("Test user not found.")

    print("\nAGENT - ARCHITECTURE RELATIONSHIP CHECK")

    agent = Agent.query.filter_by(agent_name="Test Agent").first()

    if agent:
        print("Agent:", agent.agent_name)
        print("Architecture:", agent.architecture.arch_name)

        print("Agents using this architecture:")

        for related_agent in agent.architecture.agents:
            print("-", related_agent.agent_name)
    else:
        print("Test agent not found.")


    print("\nAGENT - SYSTEM LOG RELATIONSHIP CHECK")

    agent = Agent.query.filter_by(agent_name="Test Agent").first()

    if agent:
        print("Agent:", agent.agent_name)
        print("System log count:", len(agent.system_logs))

        for system_log in agent.system_logs:
            print("Event ID:", system_log.event_id)
            print("Event source:", system_log.source)
            print("Account:", system_log.account_name)

            print("Log belongs to:", system_log.agent.agent_name)
    else:
        print("Test agent not found.")


    print("\nAGENT - NETWORK INTERFACE RELATIONSHIP CHECK")

    agent = Agent.query.filter_by(agent_name="Test Agent").first()

    if agent:
        print("Agent:", agent.agent_name)
        print("Network interface count:", len(agent.network_interfaces))

        for interface in agent.network_interfaces:
            print("Interface:", interface.interface_name)
            print("IP address:", interface.ip_address)
            print("MAC address:", interface.mac_address)

            print("Interface belongs to:", interface.agent.agent_name)
    else:
        print("Test agent not found.")

    print("\nAGENT - NETWORK CONNECTION RELATIONSHIP CHECK")

    agent = Agent.query.filter_by(agent_name="Test Agent").first()

    if agent:
        print("Agent:", agent.agent_name)
        print("Network connection count:", len(agent.network_connections))

        for connection in agent.network_connections:
            print("Local IP:", connection.local_ip)
            print("Local port:", connection.local_port)
            print("Remote IP:", connection.remote_ip)
            print("Remote port:", connection.remote_port)
            print("Direction:", connection.direction)

            print("Connection belongs to:", connection.agent.agent_name)
    else:
        print("Test agent not found.")


        print("\nADDITIONAL RELATIONSHIP CHECKS")

    # NetworkInterface - NetworkConnection
    interface = NetworkInterface.query.filter_by(
        interface_name="Ethernet"
    ).first()

    if interface:
        print("\nInterface:", interface.interface_name)
        print("Related connections:", len(interface.connections))

    # SystemLog - EventType
    system_log = SystemLog.query.first()

    if system_log:
        print("\nEvent ID:", system_log.event_id)
        print(
            "Event type:",
            system_log.event_type.event_type_name
            if system_log.event_type else "Not assigned"
        )

    # NetworkConnection - Protocol - ConnectionStatus
    connection = NetworkConnection.query.first()

    if connection:
        print("\nProtocol:", connection.protocol.protocol_name)
        print(
            "Connection status:",
            connection.connection_status.status_name
        )

    # DetectionRule - SecurityEvent
    rule = DetectionRule.query.first()

    if rule:
        print("\nDetection rule:", rule.rule_name)
        print("Related security events:", len(rule.security_events))

    # SecurityEvent relationships
    security_event = SecurityEvent.query.first()

    if security_event:
        print("\nSecurity event:", security_event.title)
        print("Agent:", security_event.agent.agent_name)
        print("Severity:", security_event.severity.severity_name)
        print("Status:", security_event.status.status_name)
        print(
            "Detection rule:",
            security_event.rule.rule_name
            if security_event.rule else "No rule"
        )

    # AuditLog - User - Action
    audit_log = AuditLog.query.first()

    if audit_log:
        print("\nAudit action:", audit_log.action.action_name)
        print(
            "User:",
            audit_log.user.username
            if audit_log.user else "System"
        )

    # Agent - Status - Configuration
    agent = Agent.query.filter_by(agent_name="Test Agent").first()

    if agent:
        print("\nAgent status records:", len(agent.statuses))
        print("Agent configurations:", len(agent.configurations))