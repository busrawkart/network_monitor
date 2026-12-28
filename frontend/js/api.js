
const API_BASE_URL = "http://127.0.0.1:5000/api";

async function apiRequest(endpoint) {
    const response = await fetch(`${API_BASE_URL}${endpoint}`);

    if (!response.ok) {
        throw new Error(`API request failed: ${response.status}`);
    }

    const result = await response.json();

    if (result.status !== "success") {
        throw new Error(result.message || "API returned an error");
    }

    return result;
}

async function getDashboardSummary() {
    const result = await apiRequest("/dashboard/summary");
    return result.data;
}

async function getAgents() {
    const result = await apiRequest("/agents");
    return result.data;
}

async function getLogs(limit = 100) {
    const result = await apiRequest(`/logs?limit=${limit}`);
    return result.data;
}

async function getConnections(limit = 100) {
    const result = await apiRequest(`/connections?limit=${limit}`);
    return result.data;
}

async function getSecurityEvents(limit = 100) {
    const result = await apiRequest(`/security-events?limit=${limit}`);
    return result.data;
}

async function getHealth() {
    const result = await apiRequest("/health");

    return {
        api: result.api,
        database: result.database
    };
}