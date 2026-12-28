
let allConnections = [];

function formatConnectionDate(dateValue) {
    if (!dateValue) {
        return "Unknown";
    }

    const date = new Date(dateValue);

    if (Number.isNaN(date.getTime())) {
        return "Unknown";
    }

    return date.toLocaleString("en-GB");
}

function createConnectionCell(value) {
    const cell = document.createElement("td");
    cell.textContent = value ?? "-";
    return cell;
}

function renderConnections(connections) {
    const tableBody = document.getElementById("connections-table-body");
    const countElement = document.getElementById("connection-count");

    tableBody.replaceChildren();

    countElement.textContent = `${connections.length} record(s)`;

    if (connections.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 6;
        cell.className = "table-message";
        cell.textContent = "No matching connections found.";

        row.appendChild(cell);
        tableBody.appendChild(row);
        return;
    }

    connections.forEach(connection => {
        const row = document.createElement("tr");

        const localAddress =
            `${connection.local_ip || "-"}:${connection.local_port ?? "-"}`;

        const remoteAddress =
            `${connection.remote_ip || "-"}:${connection.remote_port ?? "-"}`;

        row.appendChild(createConnectionCell(localAddress));
        row.appendChild(createConnectionCell(remoteAddress));
        row.appendChild(createConnectionCell(connection.protocol));
        row.appendChild(createConnectionCell(connection.direction));
        row.appendChild(createConnectionCell(connection.status));
        row.appendChild(
            createConnectionCell(formatConnectionDate(connection.last_seen))
        );

        tableBody.appendChild(row);
    });
}

function filterConnections() {
    const searchValue = document
        .getElementById("connection-search")
        .value.toLowerCase()
        .trim();

    const selectedProtocol = document
        .getElementById("protocol-filter")
        .value;

    const selectedStatus = document
        .getElementById("connection-status-filter")
        .value;

    const selectedDirection = document
        .getElementById("connection-direction-filter")
        .value;

    const filteredConnections = allConnections.filter(connection => {
        const searchableValues = [
            connection.local_ip,
            connection.local_port,
            connection.remote_ip,
            connection.remote_port,
            connection.protocol,
            connection.direction,
            connection.status
        ];

        const matchesSearch = searchableValues.some(value =>
            String(value ?? "").toLowerCase().includes(searchValue)
        );

        const matchesProtocol =
            selectedProtocol === "all" ||
            connection.protocol === selectedProtocol;

        const matchesStatus =
            selectedStatus === "all" ||
            connection.status === selectedStatus;

        const matchesDirection =
            selectedDirection === "all" ||
            connection.direction === selectedDirection;

        return (
            matchesSearch &&
            matchesProtocol &&
            matchesStatus &&
            matchesDirection
        );
    });

    renderConnections(filteredConnections);
}


async function loadConnections() {
    const errorElement = document.getElementById("connections-error");
    const limit = Number(
        document.getElementById("connection-limit").value
    );

    try {
        errorElement.textContent = "";

        allConnections = await getConnections(limit);

        filterConnections();

    } catch (error) {
        console.error("Connection loading failed:", error);

        errorElement.textContent =
            "Unable to load network connections. Check the API connection.";
    }
}

document
    .getElementById("connection-search")
    .addEventListener("input", filterConnections);

document
    .getElementById("protocol-filter")
    .addEventListener("change", filterConnections);

document
    .getElementById("connection-status-filter")
    .addEventListener("change", filterConnections);

document
    .getElementById("connection-direction-filter")
    .addEventListener("change", filterConnections);

document
    .getElementById("connection-limit")
    .addEventListener("change", loadConnections);

loadConnections();

setInterval(loadConnections, 30000);
