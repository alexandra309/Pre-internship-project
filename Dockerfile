# 1. Folosim o versiune oficială și ușoară de Python ca fundație
FROM python:3.9-slim

# 2. Creăm un folder de lucru în interiorul containerului
WORKDIR /app

# 3. Copiem lista de cumpărături și instalăm librăriile
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiem tot restul codului tău (inclusiv app.py și fișierul de stocare) în container
COPY . .

# 5. Spunem containerului că vrem să lase ușa deschisă pe portul 5000 (pentru Arrowhead/Flask)
EXPOSE 5000

# 6. Comanda finală: cum se pornește aplicația când aprindem containerul
CMD ["python", "app.py"]