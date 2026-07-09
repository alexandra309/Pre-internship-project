<<<<<<< HEAD
import os
from dotenv import load_dotenv
import telebot
import mysql.connector

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
DB_PASSWORD = os.getenv("DB_PASSWORD")

bot = telebot.TeleBot(TOKEN)

def extrage_ultimele_date():
    try:
        conexiune = mysql.connector.connect(
            host="host.docker.internal",
            user="root",
            password=DB_PASSWORD,
            database="prepractica" 
        )
        cursor = conexiune.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM senzori ORDER BY id DESC LIMIT 1")
        rezultat = cursor.fetchone()
        
        cursor.close()
        conexiune.close()
        return rezultat
    except Exception as e:
        print(f"Eroare la conectarea cu baza de date: {e}")
        return None

@bot.message_handler(commands=['start'])
def trimite_salut(message):
    bot.reply_to(message, "Salut! 🤖 Sunt online. Folosește comanda /status pentru a vedea datele de la senzori.")

@bot.message_handler(commands=['status'])
def trimite_status(message):
    date_senzor = extrage_ultimele_date()
    
    if date_senzor:
        temp = date_senzor.get('temperatura', 'N/A')
        umid = date_senzor.get('umiditate', 'N/A')
        
        mesaj_raspuns = f"📊 **Ultimele date înregistrate:**\n🌡️ Temperatură: {temp} °C\n💧 Umiditate: {umid} %"
        bot.reply_to(message, mesaj_raspuns, parse_mode='Markdown')
    else:
        bot.reply_to(message, "⚠️ Nu am putut extrage datele din baza de date. Verifică XAMPP-ul sau numele tabelului!")

print("Sistemul a pornit! Aștept comenzi...")
=======
import os
from dotenv import load_dotenv
import telebot
import mysql.connector

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
DB_PASSWORD = os.getenv("DB_PASSWORD")

bot = telebot.TeleBot(TOKEN)

def extrage_ultimele_date():
    try:
        conexiune = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password=DB_PASSWORD,
            database="prepractica" 
        )
        cursor = conexiune.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM senzori ORDER BY id DESC LIMIT 1")
        rezultat = cursor.fetchone()
        
        cursor.close()
        conexiune.close()
        return rezultat
    except Exception as e:
        print(f"Eroare la conectarea cu baza de date: {e}")
        return None

@bot.message_handler(commands=['start'])
def trimite_salut(message):
    bot.reply_to(message, "Salut! 🤖 Sunt online. Folosește comanda /status pentru a vedea datele de la senzori.")

@bot.message_handler(commands=['status'])
def trimite_status(message):
    date_senzor = extrage_ultimele_date()
    
    if date_senzor:
        temp = date_senzor.get('temperatura', 'N/A')
        umid = date_senzor.get('umiditate', 'N/A')
        
        mesaj_raspuns = f"📊 **Ultimele date înregistrate:**\n🌡️ Temperatură: {temp} °C\n💧 Umiditate: {umid} %"
        bot.reply_to(message, mesaj_raspuns, parse_mode='Markdown')
    else:
        bot.reply_to(message, "⚠️ Nu am putut extrage datele din baza de date. Verifică XAMPP-ul sau numele tabelului!")

print("Sistemul a pornit! Aștept comenzi...")
>>>>>>> f075be51f3e53d3cd21262c950cdbeed60448d5e
bot.infinity_polling()