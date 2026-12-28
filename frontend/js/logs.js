
let allLogs = [];

function formatLogDate(dateValue) {
    if (!dateValue) {
        return "Unknown";
    }

    const date = new Date(dateValue);

    if (Number.isNaN(date.getTime())) {
        return "Unknown";
    }

    return date.toLocaleString("en-GB");
}

function createLogCell(value) {
    const cell = document.createElement("td");
    cell.textContent = value ?? "-";
    return cell;
}

function renderLogs(logs) {
    const tableBody = document.getElementById("logs-table-body");
    const countElement = document.getElementById("log-count");

    tableBody.replaceChildren();

    countElement.textContent = `${logs.length} record(s)`;

    if (logs.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 6;
        cell.className = "table-message";
        cell.textContent = "No matching log records found.";

        row.appendChild(cell);
        tableBody.appendChild(row);
        return;
    }

    logs.forEach(log => {
        const row = document.createElement("tr");

        row.appendChild(createLogCell(log.event_id));
        row.appendChild(createLogCell(log.channel));
        row.appendChild(createLogCell(log.source));
        row.appendChild(createLogCell(log.account_name));
        row.appendChild(createLogCell(log.computer_name));
        row.appendChild(
            createLogCell(formatLogDate(log.event_timestamp))
        );

        tableBody.appendChild(row);
    });
}

function filterLogs() {
    const searchValue = document
        .getElementById("log-search")
        .value.toLowerCase()
        .trim();

    const selectedChannel = document
        .getElementById("channel-filter")
        .value;

    const filteredLogs = allLogs.filter(log => {
        const searchableValues = [
            log.event_id,
            log.channel,
            log.source,
            log.account_name,
            log.computer_name
        ];

        const matchesSearch = searchableValues.some(value =>
            String(value ?? "").toLowerCase().includes(searchValue)
        );

        const matchesChannel =
            selectedChannel === "all" ||
            log.channel === selectedChannel;

        return matchesSearch && matchesChannel;
    });

    renderLogs(filteredLogs);
}

async function loadLogs() {
    const errorElement = document.getElementById("logs-error");
    const limit = Number(document.getElementById("log-limit").value);

    try {
        errorElement.textContent = "";

        allLogs = await getLogs(limit);

        filterLogs();

    } catch (error) {
        console.error("Log loading failed:", error);

        errorElement.textContent =
            "Unable to load system logs. Check the API connection.";
    }
}

document
    .getElementById("log-search")
    .addEventListener("input", filterLogs);

document
    .getElementById("channel-filter")
    .addEventListener("change", filterLogs);

document
    .getElementById("log-limit")
    .addEventListener("change", loadLogs);

loadLogs();

setInterval(loadLogs, 30000);
