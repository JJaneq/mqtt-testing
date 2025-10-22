import paho.mqtt.client as mqtt
import random
import time

def file_save(msg):
    current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    with open("light_level.txt", "a") as f:
        f.write(f"{current_time} - {msg.payload.decode()}\n")

def on_connect(client, userdata, flags, rc, properties):
    print("Connected with result code " + str(rc))
    client.subscribe("sensors/light", qos=1)

def on_message(client, userdata, msg):
    print(f"Message received on topic {msg.topic}: {msg.payload.decode()}")
    file_save(msg)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect("127.0.0.1", 1883, 60)
client.loop_forever()
