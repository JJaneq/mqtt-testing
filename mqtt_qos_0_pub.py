import paho.mqtt.client as mqtt
import random
import time
import uuid

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect("127.0.0.1", 1883, 60)
client.loop_start()
uuid_str = str(uuid.uuid4())

while True:
    message = f"Sensor: {uuid_str}: Temperature: {random.randint(-40, 40)}"
    print(f"Publishing message: {message}")
    client.publish("sensors/temperature", payload=message, qos=0)
    time.sleep(1)