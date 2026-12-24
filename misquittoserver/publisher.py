
import paho.mqtt.client as mqtt
import json
import random
import time
from datetime import datetime

# MQTT configuration
BROKER = "localhost"
PORT = 1883
TOPIC = "iot/room1/sensors"

# Initialize MQTT client
client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="temperature_humidity_publisher"
)


def main():

    try:
        client.connect(BROKER, PORT, 60)
        client.loop_start()

        print("Publisher connected to MQTT Broker")

        while True:

            # Simulated sensor readings
            temperature = round(random.uniform(20, 35), 2)
            humidity = round(random.uniform(40, 80), 2)

            # Prepare JSON data
            data = {
                "temperature": temperature,
                "humidity": humidity,
                "timestamp": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            }

            # Publish data
            result = client.publish(
                TOPIC,
                json.dumps(data),
                qos=1
            )

            result.wait_for_publish()

            print("Published:", data)

            time.sleep(3)

    except KeyboardInterrupt:
        print("\nPublisher stopped")

    except Exception as error:
        print("Publisher error:", error)

    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
