import requests
import json
import socket

def inregistrare_arrowhead():
    # 1. Adresa sistemului central Arrowhead (Service Registry)
    # 8442 este portul standard de dezvoltare pentru Arrowhead
    arrowhead_url = "http://127.0.0.1:8442/serviceregistry/register"
    
    # Preluăm dinamic IP-ul mașinii tale (laptop sau container Docker)
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)

    # 2. Construim structura JSON cerută de standardul Arrowhead
    payload_inregistrare = {
        "providedService": {
            "serviceDefinition": "Alice-Blockchain-Security",
            "interfaces": ["HTTP-SECURE-JSON"]
        },
        "provider": {
            "systemName": "IoT-Telemetry-System",
            "address": local_ip,
            "port": 5000  # Portul simulat pe care va rula serviciul tău
        },
        "serviceUri": "/blockchain/status",
        "metadata": {
            "author": "Alexandra-Dumitru",
            "version": "1.0",
            "description": "Serviciu pentru imuabilitatea datelor IoT (Store & Forward)"
        }
    }

    headers = {'Content-Type': 'application/json'}

    # 3. Trimitem pachetul către rețea
    print("⏳ Se încearcă înregistrarea în ecosistemul Arrowhead...")
    try:
        response = requests.post(
            arrowhead_url, 
            data=json.dumps(payload_inregistrare), 
            headers=headers
        )
        
        # Codul HTTP 201 înseamnă "Created" (Creat cu succes)
        if response.status_code == 201:
            print("✅ Succes! Serviciul tău este acum vizibil în rețeaua Arrowhead.")
        else:
            print(f"⚠️ Eroare la înregistrare. Cod: {response.status_code}")
            print(f"Detalii: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ EROARE: Nu s-a putut găsi Arrowhead Service Registry pe rețea.")
        print("💡 Notă: Această eroare este normală acum, deoarece nucleul Arrowhead nu este pornit încă pe mașina ta.")

# === TESTAREA FUNCȚIEI ===
if __name__ == "__main__":
    inregistrare_arrowhead()