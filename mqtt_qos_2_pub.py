import paho.mqtt.client as mqtt
import random
import time
import uuid

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect("127.0.0.1", 1883, 60)
client.loop_start()
uuid_str = str(uuid.uuid4())

lock = False

while True:
    message = f"Sensor: {uuid_str}: Lock: {"Unlock" if lock else "Lock"}"
    lock = not lock
    print(f"Publishing message: {message}")
    client.publish("sensors/lock", payload=message, qos=2)
    time.sleep(random.randint(2, 10))