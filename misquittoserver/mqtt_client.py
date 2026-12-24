
import json
import threading
import paho.mqtt.client as mqtt

# MQTT configuration
BROKER = "localhost"
PORT = 1883
TOPIC = "iot/room1/sensors"

# Shared sensor data
latest_data = {
    "temperature": None,
    "humidity": None,
    "timestamp": None
}

history = []

# Thread synchronization
data_lock = threading.Lock()

# MQTT client
client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="flask_mqtt_subscriber"
)


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected to MQTT Broker")
        client.subscribe(TOPIC)
        print(f"Subscribed to: {TOPIC}")
    else:
        print("MQTT connection failed:", reason_code)


def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        temperature = float(data["temperature"])
        humidity = float(data["humidity"])
        timestamp = data.get("timestamp", "--")

        if not (0 <= humidity <= 100):
            raise ValueError("Invalid humidity value")

        if not (-50 <= temperature <= 100):
            raise ValueError("Invalid temperature value")

        reading = {
            "temperature": temperature,
            "humidity": humidity,
            "timestamp": timestamp
        }

        with data_lock:
            latest_data.update(reading)

            history.append(reading)

            # Keep only the latest 100 readings
            if len(history) > 100:
                history.pop(0)

        print("Received:", reading)

    except (ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
        print("Invalid MQTT message:", error)


def start_mqtt():
    if client.is_connected():
        return

    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, PORT, 60)

    # Run MQTT in the background
    client.loop_start()


def get_latest_data():
    with data_lock:
        return latest_data.copy()


def get_history():
    with data_lock:
        return list(history)
