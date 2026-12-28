let allAgents = [];

function formatAgentDate(dateValue) {
    if (!dateValue) {
        return "Never connected";
    }

    const date = new Date(dateValue);

    if (Number.isNaN(date.getTime())) {
        return "Unknown";
    }

    return date.toLocaleString("en-GB");
}

function getAgentStatusClass(status) {
    switch (status.toLowerCase()) {
        case "online":
            return "status-online";

        case "offline":
            return "status-offline";

        default:
            return "status-disabled";
    }
}

function updateAgentStatistics(agents) {
    const counts = {
        total: agents.length,
        online: 0,
        offline: 0,
        disabled: 0
    };

    agents.forEach(agent => {
        const status = agent.status.toLowerCase();

        if (status === "online") counts.online++;
        else if (status === "offline") counts.offline++;
        else if (status === "disabled") counts.disabled++;
    });

    document.getElementById("total-agents").textContent = counts.total;
    document.getElementById("online-agents").textContent = counts.online;
    document.getElementById("offline-agents").textContent = counts.offline;
    document.getElementById("disabled-agents").textContent = counts.disabled;
}

function renderAgents(agents) {
    const tableBody = document.getElementById("agents-table-body");
    const countElement = document.getElementById("agent-count");

    tableBody.replaceChildren();

    countElement.textContent = `${agents.length} agent(s)`;

    if (agents.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 6;
        cell.className = "table-message";
        cell.textContent = "No agents found.";

        row.appendChild(cell);
        tableBody.appendChild(row);
        return;
    }

    agents.forEach(agent => {
        const row = document.createElement("tr");

        const values = [
            agent.agent_name || "Unknown",
            agent.hostname || "Unknown",
            `${agent.os_name || "Unknown"} ${agent.os_version || ""}`.trim(),
            agent.agent_version || "Unknown"
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        const statusCell = document.createElement("td");
        const statusBadge = document.createElement("span");

        statusBadge.className =
            `status-badge ${getAgentStatusClass(agent.status)}`;

        statusBadge.textContent = agent.status;
        statusCell.appendChild(statusBadge);
        row.appendChild(statusCell);

        const lastSeenCell = document.createElement("td");
        lastSeenCell.textContent = formatAgentDate(agent.last_seen);
        row.appendChild(lastSeenCell);

        tableBody.appendChild(row);
    });
}

function filterAgents() {
    const searchValue = document
        .getElementById("agent-search")
        .value.toLowerCase()
        .trim();

    const selectedStatus = document
        .getElementById("status-filter")
        .value;

    const filteredAgents = allAgents.filter(agent => {
        const matchesSearch =
            (agent.agent_name || "").toLowerCase().includes(searchValue) ||
            (agent.hostname || "").toLowerCase().includes(searchValue);

        const matchesStatus =
            selectedStatus === "all" ||
            agent.status === selectedStatus;

        return matchesSearch && matchesStatus;
    });

    renderAgents(filteredAgents);
}

async function loadAgents() {
    const errorElement = document.getElementById("agents-error");

    try {
        errorElement.textContent = "";

        allAgents = await getAgents();

        updateAgentStatistics(allAgents);
        filterAgents();

    } catch (error) {
        console.error("Agent loading failed:", error);

        errorElement.textContent =
            "Unable to load agents. Check the API connection.";
    }
}

document
    .getElementById("agent-search")
    .addEventListener("input", filterAgents);

document
    .getElementById("status-filter")
    .addEventListener("change", filterAgents);

loadAgents();

setInterval(loadAgents, 30000);