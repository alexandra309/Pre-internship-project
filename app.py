import paho.mqtt.client as mqtt
import hashlib
import json
import time
import os
import requests
import socket
from flask import Flask, jsonify

# --- SETARI MQTT ---
BROKER = "mqtt.beia-telemetrie.ro"
PORT = 1883
# TOPIC ACTUALIZAT PENTRU GATEWAY-UL MESHLIUM
TOPIC = "+/+/AGRI_Alice/#"

# --- SETARI STOCARE LOCALA ---
FOLDER_NUME = "Alexandra_Dumitru_Local_Storage"
FISIER_BLOCKCHAIN = f"{FOLDER_NUME}/blockchain_data.json"

# --- INIT FLASK WEB SERVER ---
app = Flask(__name__)

# ==========================================
# 1. LOGICA BLOCKCHAIN
# ==========================================
class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash
        }, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = []
        if not os.path.exists(FOLDER_NUME):
            os.makedirs(FOLDER_NUME)
            
        if os.path.exists(FISIER_BLOCKCHAIN):
            with open(FISIER_BLOCKCHAIN, 'r') as f:
                try:
                    self.chain = json.load(f)
                    if self.is_chain_valid():
                        print("✅ Toate blocurile istorice sunt valide. Datele sunt sigure!")
                    else:
                        print("🚨 ALERTA DE SECURITATE: Datele au fost modificate!")
                except json.JSONDecodeError:
                    self.create_genesis_block()
        else:
            self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(0, time.time(), "Genesis Block - Inceputul", "0")
        self.chain.append(self.block_to_dict(genesis_block))
        self.save_chain()

    def block_to_dict(self, block):
        return {
            "index": block.index,
            "timestamp": block.timestamp,
            "data": block.data,
            "previous_hash": block.previous_hash,
            "hash": block.hash
        }

    def get_latest_block(self):
        return self.chain[-1]

    def calculate_dict_block_hash(self, block_dict):
        block_string = json.dumps({
            "index": block_dict["index"],
            "timestamp": block_dict["timestamp"],
            "data": block_dict["data"],
            "previous_hash": block_dict["previous_hash"]
        }, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            if current_block["hash"] != self.calculate_dict_block_hash(current_block):
                return False
            if current_block["previous_hash"] != previous_block["hash"]:
                return False
        return True

    def add_block(self, data):
        latest_block = self.get_latest_block()
        new_index = latest_block["index"] + 1
        new_block = Block(new_index, time.time(), data, latest_block["hash"])
        self.chain.append(self.block_to_dict(new_block))
        self.save_chain()
        print(f"✅ Blocul #{new_index} adaugat! Hash: {new_block.hash}")

    def save_chain(self):
        with open(FISIER_BLOCKCHAIN, 'w') as f:
            json.dump(self.chain, f, indent=4)

iot_blockchain = Blockchain()

# ==========================================
# 2. RUTARE WEB API (Răspunsuri la cereri)
# ==========================================
@app.route('/blockchain/status', methods=['GET'])
def get_status():
    """Această funcție se declanșează când Arrowhead interoghează portul 5000"""
    validitate = iot_blockchain.is_chain_valid()
    return jsonify({
        "nume_serviciu": "Alexandra-Blockchain-Security",
        "stare": "ONLINE",
        "blocuri_securizate": len(iot_blockchain.chain),
        "integritate_date": "COMPROMISĂ 🚨" if not validitate else "VALIDĂ ✅",
        "ultimele_date": iot_blockchain.get_latest_block()["data"]
    }), 200


# --- SETARI BUFFER OFFLINE ---
FISIER_BUFFER = f"{FOLDER_NUME}/buffer_offline.json"

def salveaza_in_buffer(data):
    """Salvează datele pe disc dacă pică conexiunea la rețea / cloud."""
    buffer = []
    if os.path.exists(FISIER_BUFFER):
        with open(FISIER_BUFFER, 'r') as f:
            try:
                buffer = json.load(f)
            except json.JSONDecodeError:
                pass
                
    buffer.append(data)

    with open(FISIER_BUFFER, 'w') as f:
        json.dump(buffer, f, indent=4)
    print(f"⚠️ Date salvate temporar în buffer local ({len(buffer)} pachete în așteptare).")

def auto_sync_buffer(client):
    """Verifică dacă există date în buffer și le trimite când rețeaua revine."""
    if os.path.exists(FISIER_BUFFER):
        with open(FISIER_BUFFER, 'r') as f:
            try:
                buffer = json.load(f)
            except json.JSONDecodeError:
                buffer = []

        if len(buffer) > 0:
            print(f"🔄 Sincronizare automată activată: Se trimit {len(buffer)} pachete din buffer...")

            for pachet in buffer:
                iot_blockchain.add_block(pachet) 

            os.remove(FISIER_BUFFER)
            print("✅ Sincronizare completă. Buffer-ul a fost golit.")

# ==========================================
# 3. CONEXIUNE ARROWHEAD & MQTT
# ==========================================
def inregistrare_arrowhead():
    arrowhead_url = "http://127.0.0.1:8442/serviceregistry/register"
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)

    payload = {
        "providedService": {"serviceDefinition": "Alexandra-Blockchain-Security", "interfaces": ["HTTP-SECURE-JSON"]},
        "provider": {"systemName": "IoT-Telemetry-System", "address": local_ip, "port": 5000},
        "serviceUri": "/blockchain/status",
        "metadata": {"author": "Alexandra-Dumitru", "version": "1.0"}
    }
    
    print("⏳ Se trimite prezența către Arrowhead Service Registry...")
    try:
        response = requests.post(arrowhead_url, json=payload)
        if response.status_code == 201:
            print("✅ Arrowhead a acceptat serviciul!")
    except requests.exceptions.ConnectionError:
        print("💡 Notă: Arrowhead Core nu e pornit, dar continuăm rularea sistemului local.\n")

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"🌐 Conectat MQTT. Ascultam pe fundal: {TOPIC}")
        client.subscribe(TOPIC)
        # ACTIVARE SINCRONIZARE AUTOMATĂ AICI
        auto_sync_buffer(client)

def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode('utf-8')
        data = json.loads(payload)
        iot_blockchain.add_block(data)
    except Exception as e:
        print(f"Eroare MQTT: {e}")

# ==========================================
# 4. EXECUTIA PRINCIPALA
# ==========================================
if __name__ == '__main__':
    # 1. Preluăm conexiunea MQTT și o trimitem în fundal (Thread separat)
    client = mqtt.Client(client_id="Alexandra_Blockchain_Service")
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(BROKER, PORT, 60)
    client.loop_start()  # Schimbat din loop_forever pentru a nu bloca programul

    # 2. Ne anunțăm prezența în Arrowhead
    inregistrare_arrowhead()
    
    # 3. Pornim serverul web pe firul principal de execuție
    print("🚀 Micro-serverul API a pornit! Ușa este deschisă pe portul 5000.")
    app.run(host='0.0.0.0', port=5000)