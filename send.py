import requests
import time
import json
import serial
from datetime import datetime

APP_ID = "ta-01kbn94g5ddmmj859e9d8s5fx0-5173"
API_URL = "https://api.base44.com/v1/apps/ta-01kbn94g5ddmmj859e9d8s5fx0-5173/entities/SensorReading"
API_KEY = "4db5230a9efb4208b5f1b4ffcd543774"
GREENHOUSE_ID = "" # --> mettre l'ID de la serre ici


SERIAL_PORT = "/dev/ttyUSB2"
BAUDRATE = 115200
APN = "internet"


def init_modem():
    """Initialise le module 4G SIM7600G-H"""
    ser = serial.Serial(SERIAL_PORT, BAUDRATE, timeout=1)
    
    commands = [
        'AT',                      
        'AT+CPIN?',                
        'AT+CSQ',                  
        'AT+CREG?',                
        'AT+CGATT=1',              
        f'AT+CGDCONT=1,"IP","{APN}"',  
        'AT+CGACT=1,1',            
        'AT+NETOPEN',              
    ]
    
    for cmd in commands:
        ser.write((cmd + '\r\n').encode())
        time.sleep(1)
        response = ser.read(200).decode()
        print(f"{cmd} -> {response.strip()}")
    
    ser.close()
    print("✅ Module 4G initialisé")


def lire_capteurs():
    """Lire les valeurs des capteurs - ADAPTER SELON VOS CAPTEURS"""
   
    
    return {
        "greenhouse_id": GREENHOUSE_ID,
        "temperature": 24.5,      
        "humidity": 65,          
        "luminosity": 15000,      
        "co2": 800,               
        "soil_humidity": 45,      
        "pressure": 1013,        
        "timestamp": datetime.now().isoformat()
    }


def envoyer_donnees(data):
    """Envoyer les données JSON à l'API SmartSerre"""
    try:
        response = requests.post(
            API_URL,
            json=data,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            timeout=30
        )
        
        if response.status_code in [200, 201]:
            print(f"✅ Envoyé: {data['temperature']}°C, {data['humidity']}%")
            return True
        else:
            print(f"❌ Erreur {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Erreur réseau: {e}")
        return False



print("🌱 SmartSerre - Module SIM7600G-H")
print("=" * 40)
    

init_modem()
time.sleep(5)
    

while True:
    data = lire_capteurs()
    envoyer_donnees(data)
    time.sleep(30)  
