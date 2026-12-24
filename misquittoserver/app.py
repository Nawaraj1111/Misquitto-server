
from flask import Flask, jsonify, render_template
import mqtt_client

app = Flask(__name__)


# Start MQTT subscriber
try:
    mqtt_client.start_mqtt()
    print("MQTT subscriber initialized")

except Exception as error:
    print("MQTT startup error:", error)


# Main dashboard
@app.route("/")
def dashboard():
    return render_template("index.html")


# Latest sensor readings
@app.route("/api/data")
def get_data():
    return jsonify(mqtt_client.get_latest_data())


# Historical sensor readings
@app.route("/api/history")
def get_history():
    return jsonify(mqtt_client.get_history())


# Server health check
@app.route("/api/status")
def status():

    return jsonify({
        "status": "running",
        "mqtt_connected": mqtt_client.client.is_connected(),
        "message": "IoT Monitoring Server is active"
    })


if __name__ == "__main__":

    print("Starting IoT Monitoring Server...")

    app.run(
        host="127.0.0.1",
        port=5050,
        debug=False,
        threaded=True
    )
