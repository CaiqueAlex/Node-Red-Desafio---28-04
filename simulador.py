import paho.mqtt.client as mqtt
import time
import random

# Usaremos o broker publico para simular o Mosquitto da empresa
broker = "broker.hivemq.com" 
port = 1883

client = mqtt.Client()
client.connect(broker, port)

while True:
    # Sensor 1: Sala
    temp_sala = round(random.uniform(21, 25), 1)
    client.publish("casa/sala/temp", temp_sala)
    
    # Sensor 2: Quarto
    temp_quarto = round(random.uniform(19, 22), 1)
    client.publish("casa/quarto/temp", temp_quarto)
    
    print(f"Enviado: Sala {temp_sala} | Quarto {temp_quarto}")
    time.sleep(5)