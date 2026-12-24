
// Get chart elements
const temperatureCanvas = document.getElementById(
    "temperatureChart"
);

const humidityCanvas = document.getElementById(
    "humidityChart"
);


// Temperature chart
const temperatureChart = new Chart(temperatureCanvas, {

    type: "line",

    data: {
        labels: [],

        datasets: [{
            label: "Temperature (°C)",
            data: [],
            borderColor: "#2563eb",
            backgroundColor: "rgba(37, 99, 235, 0.10)",
            fill: true,
            tension: 0.3
        }]
    },

    options: {
        responsive: true,
        animation: false,
        scales: {
            y: {
                title: {
                    display: true,
                    text: "Temperature (°C)"
                }
            }
        }
    }

});


// Humidity chart
const humidityChart = new Chart(humidityCanvas, {

    type: "line",

    data: {
        labels: [],

        datasets: [{
            label: "Humidity (%)",
            data: [],
            borderColor: "#059669",
            backgroundColor: "rgba(5, 150, 105, 0.10)",
            fill: true,
            tension: 0.3
        }]
    },

    options: {
        responsive: true,
        animation: false,
        scales: {
            y: {
                min: 0,
                max: 100,
                title: {
                    display: true,
                    text: "Humidity (%)"
                }
            }
        }
    }

});


// Update dashboard
async function updateDashboard() {

    const statusElement = document.getElementById(
        "connection-status"
    );

    try {

        // Fetch latest readings
        const response = await fetch("/api/data");

        if (!response.ok) {
            throw new Error("Unable to fetch sensor data");
        }

        const data = await response.json();

        // Fetch history
        const historyResponse = await fetch("/api/history");

        if (!historyResponse.ok) {
            throw new Error("Unable to fetch history");
        }

        const history = await historyResponse.json();

        // Update sensor cards
        document.getElementById("temperature").textContent =
            data.temperature ?? "--";

        document.getElementById("humidity").textContent =
            data.humidity ?? "--";

        document.getElementById("timestamp").textContent =
            data.timestamp ?? "--";


        // Update temperature chart
        temperatureChart.data.labels = history.map(
            item => item.timestamp
        );

        temperatureChart.data.datasets[0].data = history.map(
            item => item.temperature
        );

        temperatureChart.update();


        // Update humidity chart
        humidityChart.data.labels = history.map(
            item => item.timestamp
        );

        humidityChart.data.datasets[0].data = history.map(
            item => item.humidity
        );

        humidityChart.update();


        // Connection status
        const statusResponse = await fetch("/api/status");
        const statusData = await statusResponse.json();

        if (!statusData.mqtt_connected) {
            throw new Error("MQTT disconnected");
        }

        statusElement.textContent = "MQTT Connected";
        statusElement.classList.remove("disconnected");

    }

    catch (error) {

        console.error("Dashboard error:", error);

        statusElement.textContent = "Connection Error";
        statusElement.classList.add("disconnected");

    }

}


// Initial update
updateDashboard();


// Refresh every two seconds
setInterval(updateDashboard, 2000);
