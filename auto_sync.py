import json
import os
import time
import random

# Fișierul unde vom ține datele captive pe timpul penei de internet
BUFFER_FILE = "buffer_offline.json"

def incearca_trimitere_cloud(date_senzor, internet_activ):
    """Simulează trimiterea datelor către Cloud (ex: InfluxDB/MQTT)."""
    if not internet_activ:
        # Generăm intenționat o eroare dacă nu avem internet
        raise ConnectionError("Fără conexiune la internet!")
    
    print(f"✅ [CLOUD] Date transmise cu succes: {date_senzor}")

def salveaza_in_buffer(date_senzor):
    """Store: Salvează datele local când pică internetul."""
    buffer = []
    
    # Dacă fișierul există deja, citim ce e în el
    if os.path.exists(BUFFER_FILE):
        with open(BUFFER_FILE, "r") as file:
            try:
                buffer = json.load(file)
            except json.JSONDecodeError:
                pass
    
    # Adăugăm citirea curentă în coadă
    buffer.append(date_senzor)
    
    # Rescriem fișierul pe hard disk
    with open(BUFFER_FILE, "w") as file:
        json.dump(buffer, file, indent=4)
        
    print(f"⚠️ [OFFLINE] Date salvate local în buffer. (Pachete în așteptare: {len(buffer)})")

def auto_sync_buffer():
    """Forward: Verifică dacă avem date restante și le trimite când revine netul."""
    if os.path.exists(BUFFER_FILE):
        with open(BUFFER_FILE, "r") as file:
            try:
                buffer = json.load(file)
            except json.JSONDecodeError:
                buffer = []
        
        if len(buffer) > 0:
            print(f"🔄 [AUTO-SYNC] Am detectat {len(buffer)} pachete restante din timpul avariei.")
            print("🔄 [AUTO-SYNC] Încep descărcarea buffer-ului către Cloud...")
            
            for pachet in buffer:
                print(f"   -> Se recuperează și trimite: {pachet}")
                time.sleep(0.5) # Simulam timpul de transmitere
            
            # După ce am trimis cu succes tot, ștergem fișierul de pe disc
            os.remove(BUFFER_FILE)
            print("✅ [AUTO-SYNC] Sincronizare completă! Sistemul este la zi.\n")

# === ZONA DE SIMULARE A AVARIEI ===
def ruleaza_simulare():
    print("--- START SISTEM IOT AUTO-SYNC ---\n")
    
    # Simulăm starea rețelei: True = Avem net, False = Pană de internet
    stari_retea = [True, False, False, True, True] 
    
    for i, status_internet in enumerate(stari_retea):
        # 1. Senzorul citește temperatura curentă
        date_curente = {
            "id_citire": i + 1,
            "temperatura": round(random.uniform(20.0, 25.0), 1),
            "timestamp": int(time.time())
        }
        
        print(f"[{i+1}] Senzorul a citit: {date_curente['temperatura']}°C. Status rețea: {'ONLINE' if status_internet else 'OFFLINE'}")
        
        # 2. Dacă avem net, întâi verificăm dacă trebuie să facem Auto-Sync la datele vechi
        if status_internet:
            auto_sync_buffer()
            
        # 3. Încercăm să trimitem datele abia citite
        try:
            incearca_trimitere_cloud(date_curente, internet_activ=status_internet)
        except ConnectionError:
            salveaza_in_buffer(date_curente)
            
        print("-" * 50)
        time.sleep(2) # Așteptăm 2 secunde până la următoarea citire a senzorului

if __name__ == "__main__":
    ruleaza_simulare()