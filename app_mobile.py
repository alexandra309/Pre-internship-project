import streamlit as st
import mysql.connector
import pandas as pd
import os
from dotenv import load_dotenv

# 1. Încărcăm parola din fișierul .env
load_dotenv()
DB_PASSWORD = os.getenv("DB_PASSWORD")

# 2. Configurarea paginii (cum se va vedea pe telefon)
st.set_page_config(page_title="Senzori Live", page_icon="🌡️", layout="centered")
st.title("📱 Dashboard IoT Live")

# 3. Funcția de extragere a datelor (luăm ultimele 20 de rânduri pentru grafic)
# @st.cache_data memorează datele câteva secunde pentru a nu bloca baza de date
@st.cache_data(ttl=10) 
def extrage_istoric():
    try:
        conexiune = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password=DB_PASSWORD,
            database="prepractica"
        )
        # Extragem ultimele 20 de înregistrări
        query = "SELECT data_timp, temperatura, umiditate FROM senzori ORDER BY id DESC LIMIT 20"
        df = pd.read_sql(query, conexiune)
        conexiune.close()
        return df
    except Exception as e:
        st.error(f"Eroare la conectarea cu baza de date: {e}")
        return pd.DataFrame()

# 4. Construirea interfeței grafice
df = extrage_istoric()

if not df.empty:
    # Luăm prima linie (cea mai recentă) pentru cardurile principale
    temp_curenta = df.iloc[0]['temperatura']
    umid_curenta = df.iloc[0]['umiditate']

    # Afișăm valorile curente pe două coloane (arată excelent pe mobil)
    col1, col2 = st.columns(2)
    col1.metric(label="🌡️ Temperatură", value=f"{temp_curenta} °C")
    col2.metric(label="💧 Umiditate", value=f"{umid_curenta} %")

    st.divider() # O linie de separare vizuală

    # Pregătim datele pentru grafic (le ordonăm cronologic de la stânga la dreapta)
    df = df.sort_values(by='data_timp')
    df = df.set_index('data_timp') # Setăm axa X să fie timpul

    st.subheader("📈 Evoluție recentă")
    # Streamlit desenează graficul automat pe baza coloanelor din baza de date
    st.line_chart(df[['temperatura', 'umiditate']])
else:
    st.warning("Nu am găsit date în tabelul senzori!")

# Buton de reîncărcare manuală
if st.button("🔄 Actualizează Datele"):
    st.rerun()