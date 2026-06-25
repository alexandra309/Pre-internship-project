import paho.mqtt.client as mqtt
import json
import time
import random

broker = "mqtt.beia-telemetrie.ro"
port = 1883
topic = "training/device/alexandra_dumitru/senzori"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "Senzor_Virtual_1")
client.connect(broker, port)
client.loop_start()

print("Senzorul virtual a pornit! Trimit date...")


try:
    while True:
        temp = round(random.uniform(20.0, 30.0), 2)
        hum = round(random.uniform(40.0, 60.0), 2)
        
        payload = json.dumps({"temperatura": temp, "umiditate": hum})
        
        client.publish(topic, payload)
        
        print(f"Pachet trimis: {payload}")
        time.sleep(5)  
        
except KeyboardInterrupt:
    print("\nSenzor oprit manual.")
    client.disconnect()