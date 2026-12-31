
const API_URL = "http://127.0.0.1:8000/api/analytics";


function displayAnalytics(data) {

    // Dashboard metrics
    document.getElementById("total-commits").textContent =
        data.total_commits;

    document.getElementById("coding-hours").textContent =
        data.coding_hours;

    document.getElementById("meeting-count").textContent =
        data.meeting_count;

    document.getElementById("interruptions").textContent =
        data.interruptions;

    document.getElementById("total-events").textContent =
        data.total_events;

    document.getElementById("activity-minutes").textContent =
        data.total_activity_minutes;

    // Focus analysis
    document.getElementById("focus-score").textContent =
        data.focus_score + " / 100";

    document.getElementById("cognitive-load").textContent =
        data.cognitive_load;

    document.getElementById("developer-insight").textContent =
        data.insight;

    // Draw charts
    if (typeof Plotly !== "undefined") {

        // Activity duration chart
        const activityTypes =
            Object.keys(data.activity_breakdown);

        const activityMinutes =
            Object.values(data.activity_breakdown);

        Plotly.newPlot(
            "activity-chart",
            [{
                x: activityTypes,
                y: activityMinutes,
                type: "bar",
                marker: {
                    color: "#818cf8"
                }
            }],
            {
                paper_bgcolor: "#1e293b",
                plot_bgcolor: "#1e293b",
                font: { color: "#f8fafc" },
                xaxis: { title: "Activity Type" },
                yaxis: { title: "Minutes" },
                margin: { t: 20, b: 60, l: 50, r: 20 }
            },
            { responsive: true }
        );

        // Message distribution chart
        const messageTypes =
            Object.keys(data.message_breakdown);

        const messageCounts =
            Object.values(data.message_breakdown);

        Plotly.newPlot(
            "message-chart",
            [{
                labels: messageTypes,
                values: messageCounts,
                type: "pie",
                hole: 0.4
            }],
            {
                paper_bgcolor: "#1e293b",
                plot_bgcolor: "#1e293b",
                font: { color: "#f8fafc" },
                margin: { t: 20, b: 20, l: 20, r: 20 }
            },
            { responsive: true }
        );
    }
}


async function loadAnalytics() {

    const status = document.getElementById("status");

    status.textContent = "Loading analytics...";

    try {

        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("API request failed");
        }

        const result = await response.json();

        if (!result.success || !result.analytics) {
            throw new Error("Invalid analytics response");
        }

        displayAnalytics(result.analytics);

        localStorage.setItem(
            "cognistream_analytics",
            JSON.stringify(result.analytics)
        );

        status.textContent =
            "Live analytics connected successfully!";

    } catch (error) {

        console.error("Analytics Error:", error);

        const savedData = localStorage.getItem(
            "cognistream_analytics"
        );

        if (savedData) {

            displayAnalytics(JSON.parse(savedData));

            status.textContent =
                "Showing saved analytics data.";

        } else {

            status.textContent =
                "Unable to connect to backend.";
        }
    }
}


document.getElementById("refresh-btn").addEventListener(
    "click",
    loadAnalytics
);

loadAnalytics();


// Step 9 - Developer Activity Tracking

const activityForm = document.getElementById("activity-form");

activityForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const status = document.getElementById("tracking-status");

    const activityData = {
        event_type: document.getElementById("event-type").value,

        application: document.getElementById("application").value.trim(),

        duration_minutes: Number(
            document.getElementById("duration").value
        )
    };

    if (
        !activityData.application ||
        !Number.isInteger(activityData.duration_minutes) ||
        activityData.duration_minutes < 1 ||
        activityData.duration_minutes > 1440
    ) {
        status.textContent = "Please enter valid activity details.";
        return;
    }

    status.textContent = "Saving activity...";

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/api/events",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(activityData)
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.detail
                    ? JSON.stringify(result.detail)
                    : "Unable to save activity"
            );
        }

        status.textContent = "Activity saved successfully!";

        activityForm.reset();

        document.getElementById("application").value = "VS Code";

        // Refresh dashboard metrics and charts
        await loadAnalytics();
        await loadHistory();

    } catch (error) {

        console.error("Activity Tracking Error:", error);

        status.textContent = "Error: " + error.message;
    }

});



// Step 10 - Activity History

async function loadHistory(selectedDate = "") {

    const status = document.getElementById("history-status");
    const tableBody = document.getElementById("history-table-body");

    status.textContent = "Loading activity history...";

    try {

        let url = "http://127.0.0.1:8000/api/events/history";

        if (selectedDate) {
            url += "?selected_date=" +
                encodeURIComponent(selectedDate);
        }

        const response = await fetch(url);

        if (!response.ok) {
            throw new Error("Unable to load activity history");
        }

        const result = await response.json();

        document.getElementById("history-total").textContent =
            result.total_records;

        document.getElementById("history-minutes").textContent =
            result.total_minutes;

        tableBody.replaceChildren();

        if (result.events.length === 0) {

            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = 5;
            cell.textContent = "No activities found.";

            row.appendChild(cell);
            tableBody.appendChild(row);

        } else {

            result.events.forEach(activity => {

                const row = document.createElement("tr");

                const values = [
                    activity.event_id,
                    activity.event_type,
                    activity.application,
                    activity.duration_minutes + " min",
                    activity.timestamp
                ];

                values.forEach(value => {

                    const cell = document.createElement("td");

                    cell.textContent = value;

                    row.appendChild(cell);

                });

                tableBody.appendChild(row);

            });

        }

        status.textContent = "Activity history loaded successfully.";

    } catch (error) {

        console.error("History Error:", error);

        status.textContent = error.message;

        tableBody.replaceChildren();

        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 5;
        cell.textContent = "Unable to load activity history.";

        row.appendChild(cell);
        tableBody.appendChild(row);

    }
}


// Filter activities by date

document.getElementById("filter-history").addEventListener(
    "click",
    function() {

        const selectedDate =
            document.getElementById("history-date").value;

        if (!selectedDate) {

            document.getElementById("history-status").textContent =
                "Please select a date.";

            return;
        }

        loadHistory(selectedDate);

    }
);


// Show all activities

document.getElementById("clear-filter").addEventListener(
    "click",
    function() {

        document.getElementById("history-date").value = "";

        loadHistory();

    }
);


// Load history when dashboard opens

loadHistory();


// Step 11 - Weekly Productivity Report

async function loadWeeklyReport() {

    const status = document.getElementById("weekly-status");

    status.textContent = "Loading weekly report...";

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/api/reports/weekly"
        );

        if (!response.ok) {
            throw new Error("Unable to load weekly report");
        }

        const result = await response.json();

        if (!result.success) {
            throw new Error("Invalid weekly report response");
        }

        // Display report period
        document.getElementById("weekly-period").textContent =
            "Week: " + result.week_start +
            " to " + result.week_end;

        // Display weekly metrics
        document.getElementById("weekly-coding").textContent =
            result.coding_hours + " hrs";

        document.getElementById("weekly-meetings").textContent =
            result.meeting_count;

        document.getElementById("weekly-breaks").textContent =
            result.break_minutes + " min";

        document.getElementById("weekly-commits").textContent =
            result.total_commits;

        document.getElementById("weekly-interruptions").textContent =
            result.interruptions;

        document.getElementById("weekly-events").textContent =
            result.total_events;

        // Daily coding chart
        const dates = result.daily_report.map(
            item => item.date
        );

        const minutes = result.daily_report.map(
            item => item.coding_minutes
        );

        Plotly.newPlot(
            "weekly-chart",
            [{
                x: dates,
                y: minutes,
                type: "bar",
                marker: {
                    color: "#818cf8"
                }
            }],
            {
                paper_bgcolor: "#1e293b",
                plot_bgcolor: "#1e293b",
                font: {
                    color: "#f8fafc"
                },
                xaxis: {
                    title: "Date"
                },
                yaxis: {
                    title: "Coding Minutes",
                    rangemode: "tozero"
                },
                margin: {
                    t: 20,
                    b: 70,
                    l: 55,
                    r: 20
                }
            },
            {
                responsive: true
            }
        );

        status.textContent =
            "Weekly productivity report loaded successfully!";

    } catch (error) {

        console.error("Weekly Report Error:", error);

        status.textContent = error.message;

    }
}


// Load weekly report when dashboard opens

loadWeeklyReport();

// Step 12 - Export Reports

function downloadCSV() {
    window.location.href =
        "http://127.0.0.1:8000/api/export/csv";
}

function downloadPDF() {
    window.location.href =
        "http://127.0.0.1:8000/api/export/pdf";
}
// Step 13 - Dashboard Refresh

async function refreshDashboard() {

    const button = document.getElementById(
        "refresh-dashboard"
    );

    button.disabled = true;
    button.textContent = "Refreshing...";

    try {

        await loadAnalytics();
        await loadHistory();
        await loadWeeklyReport();

        button.textContent = "Updated Successfully!";

    } catch (error) {

        console.error("Dashboard refresh error:", error);

        button.textContent = "Refresh Failed";

    } finally {

        setTimeout(() => {
            button.disabled = false;
            button.textContent = "Refresh Dashboard";
        }, 1500);

    }
}