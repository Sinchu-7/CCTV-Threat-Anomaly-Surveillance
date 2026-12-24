
const API_URL = "http://127.0.0.1:5000";

// Check backend connection
async function checkBackend() {
    const statusElement = document.getElementById("connectionStatus");

    try {
        const response = await fetch(`${API_URL}/`);

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        statusElement.innerHTML = `
            <span class="status-dot"></span>
            Backend Connected
        `;

    } catch (error) {
        statusElement.innerHTML = `
            <span class="status-dot"></span>
            Backend Disconnected
        `;

        console.error("Backend error:", error);
    }
}


// Load surveillance events
async function loadEvents() {
    const tableBody = document.getElementById("eventTableBody");

    try {
        tableBody.innerHTML = `
            <tr>
                <td colspan="5" class="loading">
                    Loading events...
                </td>
            </tr>
        `;

        const response = await fetch(`${API_URL}/api/events`);

        if (!response.ok) {
            throw new Error("Unable to retrieve events");
        }

        const data = await response.json();

        const events = data.events || [];

        // Update dashboard statistics
        document.getElementById("totalEvents").textContent =
            data.total_events ?? events.length;

        const threatCount = events.filter(event =>
            event.event_type.toLowerCase().includes("threat")
        ).length;

        const anomalyCount = events.filter(event =>
            event.event_type.toLowerCase().includes("anomaly")
        ).length;

        document.getElementById("threatEvents").textContent =
            threatCount;

        document.getElementById("anomalyEvents").textContent =
            anomalyCount;

        // Display event history
        if (events.length === 0) {
            tableBody.innerHTML = `
                <tr>
                    <td colspan="5" class="loading">
                        No surveillance events recorded.
                    </td>
                </tr>
            `;
            return;
        }

        tableBody.innerHTML = events.map(event => `
            <tr>
                <td>${event.id}</td>
                <td>${escapeHTML(event.event_type)}</td>
                <td>${escapeHTML(event.camera_id)}</td>
                <td>${escapeHTML(event.timestamp)}</td>
                <td>${escapeHTML(event.description)}</td>
            </tr>
        `).join("");

    } catch (error) {
        console.error("Event loading error:", error);

        tableBody.innerHTML = `
            <tr>
                <td colspan="5" class="loading">
                    Failed to load surveillance events.
                </td>
            </tr>
        `;
    }
}


// Safely display API text
function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}


// Initialize dashboard
document.addEventListener("DOMContentLoaded", () => {
    checkBackend();
    loadEvents();
});
