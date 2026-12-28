
function updateText(elementId, value) {
    const element = document.getElementById(elementId);

    if (element) {
        element.textContent = value ?? 0;
    }
}

function formatDate(dateValue) {
    if (!dateValue) {
        return "Never connected";
    }

    return new Date(dateValue).toLocaleString("en-GB");
}

function getStatusClass(status) {
    switch (status.toLowerCase()) {
        case "online":
            return "status-online";

        case "offline":
            return "status-offline";

        default:
            return "status-disabled";
    }
}

function updateHealthIndicator(indicatorId, textId, status, isOnline) {
    const indicator = document.getElementById(indicatorId);
    const text = document.getElementById(textId);

    if (!indicator || !text) {
        return;
    }

    indicator.className = "status-indicator";

    if (isOnline) {
        indicator.classList.add("health-online");
    } else {
        indicator.classList.add("health-offline");
    }

    text.textContent = status;
}

async function loadSystemHealth() {
    try {
        const health = await getHealth();

        updateHealthIndicator(
            "api-status-indicator",
            "api-status-text",
            health.api,
            health.api === "online"
        );

        updateHealthIndicator(
            "database-status-indicator",
            "database-status-text",
            health.database,
            health.database === "connected"
        );

    } catch (error) {
        console.error("System health check failed:", error);

        updateHealthIndicator(
            "api-status-indicator",
            "api-status-text",
            "Offline",
            false
        );

        updateHealthIndicator(
            "database-status-indicator",
            "database-status-text",
            "Unavailable",
            false
        );
    }
}

function renderAgents(agents) {
    const container = document.getElementById("agent-status");

    container.innerHTML = "";

    if (!agents || agents.length === 0) {
        container.textContent = "No agents found.";
        return;
    }

    agents.forEach(agent => {
        const agentCard = document.createElement("div");
        agentCard.className = "agent-info";

        const details = document.createElement("div");
        details.className = "agent-details";

        const name = document.createElement("strong");
        name.textContent = agent.agent_name;

        const hostname = document.createElement("span");
        hostname.textContent = `Hostname: ${agent.hostname || "Unknown"}`;

        const lastSeen = document.createElement("span");
        lastSeen.textContent = `Last seen: ${formatDate(agent.last_seen)}`;

        details.append(name, hostname, lastSeen);

        const status = document.createElement("span");
        status.className = `status-badge ${getStatusClass(agent.status)}`;
        status.textContent = agent.status;

        agentCard.append(details, status);
        container.appendChild(agentCard);
    });
}

async function loadDashboard() {
    try {
        const [summary, agents] = await Promise.all([
            getDashboardSummary(),
            getAgents()
        ]);

        // Agent statistics
        updateText("total-agents", summary.agents.total);

        updateText(
            "agent-status-summary",
            `Online: ${summary.agents.online} | Offline: ${summary.agents.offline}`
        );

        // System log statistics
        updateText("total-logs", summary.system_logs.total);

        // Security statistics
        updateText(
            "total-security-events",
            summary.security_events.total
        );

        updateText(
            "new-alerts",
            summary.security_events.new
        );

        updateText(
            "critical-events",
            summary.security_events.critical
        );

        updateText(
            "new-security-events",
            summary.security_events.new
        );

        updateText(
            "all-security-events",
            summary.security_events.total
        );

        // Agent information
        renderAgents(agents);

    } catch (error) {
        console.error("Dashboard loading failed:", error);

        document.getElementById("agent-status").textContent =
            "Unable to load dashboard data. Check the API connection.";
    }
}

// Initial dashboard load
loadDashboard();
loadSystemHealth();

// Refresh dashboard every 30 seconds
setInterval(loadDashboard, 10000);
setInterval(loadSystemHealth, 10000);
