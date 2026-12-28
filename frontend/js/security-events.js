
let allSecurityEvents = [];

function formatSecurityDate(dateValue) {
    if (!dateValue) {
        return "Unknown";
    }

    const date = new Date(dateValue);

    if (Number.isNaN(date.getTime())) {
        return "Unknown";
    }

    return date.toLocaleString("en-GB");
}

function createSecurityCell(value) {
    const cell = document.createElement("td");
    cell.textContent = value ?? "-";
    return cell;
}

function renderSecurityEvents(events) {
    const tableBody = document.getElementById(
        "security-events-table-body"
    );

    const countElement = document.getElementById(
        "security-event-count"
    );

    tableBody.replaceChildren();

    countElement.textContent = `${events.length} record(s)`;

    if (events.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 6;
        cell.className = "table-message";
        cell.textContent = "No matching security events found.";

        row.appendChild(cell);
        tableBody.appendChild(row);
        return;
    }

    events.forEach(event => {
        const row = document.createElement("tr");

        row.classList.add("clickable-row");

        row.addEventListener("click", () => {
            showSecurityEventDetails(event);
        });

        row.appendChild(createSecurityCell(event.title));

        const severityCell = document.createElement("td");
        const severityBadge = document.createElement("span");

        severityBadge.className =
            `severity-badge severity-${String(event.severity || "")
                .toLowerCase()}`;

        severityBadge.textContent = event.severity || "-";
        severityCell.appendChild(severityBadge);
        row.appendChild(severityCell);

        const statusCell = document.createElement("td");
        const statusBadge = document.createElement("span");

        statusBadge.className =
            `security-status-badge security-status-${String(event.status || "")
                .toLowerCase()}`;

        statusBadge.textContent =
            event.status === "FalsePositive"
                ? "False Positive"
                : event.status || "-";

        statusCell.appendChild(statusBadge);
        row.appendChild(statusCell);
    
        row.appendChild(createSecurityCell(event.rule));
        row.appendChild(createSecurityCell(event.agent_id));
        row.appendChild(
            createSecurityCell(formatSecurityDate(event.detected_at))
        );

        tableBody.appendChild(row);
    });
}

function filterSecurityEvents() {
    const searchValue = document
        .getElementById("security-search")
        .value.toLowerCase()
        .trim();

    const selectedSeverity = document
        .getElementById("severity-filter")
        .value;

    const selectedStatus = document
        .getElementById("security-status-filter")
        .value;

    const filteredEvents = allSecurityEvents.filter(event => {
        const searchableValues = [
            event.title,
            event.description,
            event.rule,
            event.severity,
            event.status,
            event.agent_id
        ];

        const matchesSearch = searchableValues.some(value =>
            String(value ?? "").toLowerCase().includes(searchValue)
        );

        const matchesSeverity =
            selectedSeverity === "all" ||
            event.severity === selectedSeverity;

        const matchesStatus =
            selectedStatus === "all" ||
            event.status === selectedStatus;

        return matchesSearch && matchesSeverity && matchesStatus;
    });

    renderSecurityEvents(filteredEvents);
}

async function loadSecurityEvents() {
    const errorElement = document.getElementById(
        "security-events-error"
    );

    const limit = Number(
        document.getElementById("security-event-limit").value
    );

    try {
        errorElement.textContent = "";

        allSecurityEvents = await getSecurityEvents(limit);

        filterSecurityEvents();

    } catch (error) {
        console.error("Security events loading failed:", error);

        errorElement.textContent =
            "Unable to load security events. Check the API connection.";
    }
}

document
    .getElementById("security-search")
    .addEventListener("input", filterSecurityEvents);

document
    .getElementById("severity-filter")
    .addEventListener("change", filterSecurityEvents);

document
    .getElementById("security-status-filter")
    .addEventListener("change", filterSecurityEvents);

document
    .getElementById("security-event-limit")
    .addEventListener("change", loadSecurityEvents);

// Security Event Detail Modal

function showSecurityEventDetails(event) {
    const modal = document.getElementById("security-event-modal");
    const details = document.getElementById("security-event-details");

    details.replaceChildren();

    const fields = [
        ["Title", event.title],
        ["Severity", event.severity],
        ["Status", event.status],
        ["Rule", event.rule],
        ["Description", event.description],
        ["Security Event ID", event.security_id],
        ["System Log ID", event.system_log_id],
        ["Agent ID", event.agent_id],
        ["Connection ID", event.connection_id],
        ["Detected At", formatSecurityDate(event.detected_at)]
    ];

    fields.forEach(([label, value]) => {
        const item = document.createElement("div");
        item.className = "detail-item";

        if (label === "Description") {
            item.classList.add("full-width");
        }

        const labelElement = document.createElement("span");
        labelElement.className = "detail-label";
        labelElement.textContent = label;

        const valueElement = document.createElement("span");
        valueElement.className = "detail-value";
        valueElement.textContent = value ?? "-";

        item.appendChild(labelElement);
        item.appendChild(valueElement);

        details.appendChild(item);
    });

    modal.classList.remove("hidden");
}

function closeSecurityEventModal() {
    document
        .getElementById("security-event-modal")
        .classList.add("hidden");
}

document
    .getElementById("close-security-modal")
    .addEventListener("click", closeSecurityEventModal);

document
    .getElementById("security-event-modal")
    .addEventListener("click", event => {
        if (event.target.id === "security-event-modal") {
            closeSecurityEventModal();
        }
    });

    loadSecurityEvents();

setInterval(loadSecurityEvents, 30000);
