import paho.mqtt.client as mqtt
import random
import time

def file_save(msg):
    with open("mqtt_messages.txt", "a") as f:
        f.write(f"{msg.payload.decode()}\n")

def on_connect(client, userdata, flags, rc, properties):
    print("Connected with result code " + str(rc))
    client.subscribe("sensors/temperature", qos=0)

def on_message(client, userdata, msg):
    print(f"Message received on topic {msg.topic}: {msg.payload.decode()}")
    file_save(msg)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect("127.0.0.1", 1883, 60)
client.loop_forever()
