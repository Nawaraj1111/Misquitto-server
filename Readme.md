# IoT Temperature and Humidity Monitoring System

A real-time IoT monitoring system that collects, publishes, subscribes to, and visualizes temperature and humidity data using **Mosquitto MQTT, Python, Flask, and Chart.js**.

## 1. Project Overview

This project implements an IoT-based environmental monitoring system. It uses MQTT communication to transfer sensor readings between a publisher and subscriber through a Mosquitto broker.

A Flask web server receives the sensor data and provides REST API endpoints. The web dashboard displays real-time temperature and humidity readings along with historical data through interactive line charts.

The system currently uses simulated sensor readings generated using Python. It can later be integrated with physical sensors such as DHT11 or DHT22.

## 2. Features

- Real-time temperature monitoring (°C).
- Real-time humidity monitoring (%).
- MQTT-based publish and subscribe communication.
- Mosquitto MQTT broker integration.
- Flask-based web server and REST API.
- Interactive temperature and humidity charts.
- Automatic dashboard updates every 2 seconds.
- MQTT connection status monitoring.
- Historical sensor readings (last 100 records).

## 3. Technologies Used

| Technology | Purpose                         |
| ---------- | ------------------------------- |
| Python     | Core programming language       |
| Mosquitto  | MQTT message broker             |
| Paho MQTT  | MQTT publishing and subscribing |
| Flask      | Backend web framework           |
| HTML5      | Dashboard structure             |
| CSS3       | Dashboard styling               |
| JavaScript | Dynamic dashboard updates       |
| Chart.js   | Data visualization              |

## 4. System Architecture

The system follows a publisher-broker-subscriber architecture.

1. **Publisher:** Generates temperature and humidity readings and publishes them to the MQTT broker.
2. **Mosquitto Broker:** Receives MQTT messages and distributes them to subscribed clients.
3. **MQTT Subscriber:** Receives sensor data and maintains the latest readings and historical records.
4. **Flask Server:** Provides REST API endpoints to access sensor data.
5. **Web Dashboard:** Displays sensor readings and historical charts.

### Data Flow

```text
Python Publisher
       |
       | MQTT Publish
       v
Mosquitto MQTT Broker
       |
       | MQTT Subscribe
       v
Python MQTT Subscriber
       |
       v
Flask Web Server
       |
       | REST API
       v
Web Dashboard
       |
       v
Temperature & Humidity Charts
```

## 5. Project Structure

```text
misquittoserver/
│
├── app.py
├── mqtt_client.py
├── publisher.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── .venv/
│
└── README.md
```

## 6. Installation and Setup

### Prerequisites

Ensure the following are installed:

- Python 3.10 or later
- Mosquitto MQTT Broker
- pip package manager
- Modern web browser

### Step 1: Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd misquittoserver
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment on macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install Flask paho-mqtt
```

## 7. Running the Application

Make sure the Mosquitto broker is running before starting the application.

### Terminal 1: Start MQTT Publisher

```bash
python publisher.py
```

The publisher generates simulated temperature and humidity readings and sends them to the MQTT broker every three seconds.

### Terminal 2: Start Flask Server and MQTT Subscriber

```bash
python app.py
```

The MQTT subscriber starts automatically when Flask imports the MQTT client module.

### Step 3: Open the Dashboard

Open your browser and visit:

```text
http://127.0.0.1:5050/
```

The dashboard automatically refreshes sensor readings every two seconds.

## 8. MQTT Configuration

The project uses the following MQTT configuration:

| Parameter | Value             |
| --------- | ----------------- |
| Broker    | localhost         |
| Port      | 1883              |
| Topic     | iot/room1/sensors |
| Protocol  | MQTT              |
| QoS       | 1                 |

### Example MQTT Message

```json
{
  "temperature": 28.5,
  "humidity": 65.2,
  "timestamp": "2026-12-24 22:00:00"
}
```

## 9. REST API Endpoints

The Flask server provides the following endpoints:

| Endpoint       | Method | Description                              |
| -------------- | ------ | ---------------------------------------- |
| `/`            | GET    | Displays the monitoring dashboard        |
| `/api/data`    | GET    | Returns the latest sensor readings       |
| `/api/history` | GET    | Returns historical sensor readings       |
| `/api/status`  | GET    | Checks server and MQTT connection status |

### Example API Response

```json
{
  "temperature": 28.5,
  "humidity": 65.2,
  "timestamp": "2026-12-24 22:00:00"
}
```

## 10. Dashboard

The web dashboard provides:

- Current temperature readings.
- Current humidity readings.
- MQTT connection status.
- Last updated timestamp.
- Temperature history line chart.
- Humidity history line chart.

## 11. Future Improvements

Potential improvements include:

- Integration with physical ESP32 and DHT22 sensors.
- SQLite database for permanent sensor data storage.
- WebSocket communication for instant dashboard updates.
- Multiple sensor and room monitoring.
- Temperature and humidity threshold alerts.
- Historical data filtering and date-based analysis.

## 12. Author

Developed as an IoT monitoring project using Python, MQTT, and Flask and Developed for Open source

## 13. License

This project is available for educational and research purposes.
