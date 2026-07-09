import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()
DB_PASSWORD = os.getenv("DB_PASSWORD")

try:
    conexiune = mysql.connector.connect(
        host="127.0.0.1", 
        user="root",
        password=DB_PASSWORD,
        database="prepractica"
    )
    cursor = conexiune.cursor(dictionary=True)
    
    # Cerem ultimele 3 rânduri în loc de unul singur
    cursor.execute("SELECT * FROM senzori ORDER BY id DESC LIMIT 3")
    rezultate = cursor.fetchall()
    
    print("Ultimele 3 rânduri găsite în MySQL sunt:")
    for rand in rezultate:
        print(rand)
        
    cursor.close()
    conexiune.close()
except Exception as e:
    print(f"Eroare: {e}")