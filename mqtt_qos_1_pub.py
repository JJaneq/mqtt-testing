import paho.mqtt.client as mqtt
import random
import time
import uuid

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect("127.0.0.1", 1883, 60)
client.loop_start()
uuid_str = str(uuid.uuid4())

while True:
    message = f"Sensor: {uuid_str}: Light: {random.randint(0, 100)}"
    print(f"Publishing message: {message}")
    client.publish("sensors/light", payload=message, qos=1)
    time.sleep(random.randint(2, 10))