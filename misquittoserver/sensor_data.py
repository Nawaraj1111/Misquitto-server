
from datetime import datetime
import threading

sensor_data = {
    "temperature": None,
    "humidity": None,
    "timestamp": None
}

sensor_history = []

MAX_HISTORY = 50

data_lock = threading.Lock()


def update_sensor_data(temperature, humidity):

    reading = {
        "temperature": temperature,
        "humidity": humidity,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }

    with data_lock:

        sensor_data.update(reading)

        sensor_history.append(reading)

        if len(sensor_history) > MAX_HISTORY:
            sensor_history.pop(0)


def get_latest_data():

    with data_lock:
        return sensor_data.copy()


def get_sensor_history():

    with data_lock:
        return list(sensor_history)
