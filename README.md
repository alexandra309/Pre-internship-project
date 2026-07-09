# End-to-End IoT Telemetry & Monitoring System

##  Overview
This repository contains the software architecture for a comprehensive, hybrid IoT telemetry and monitoring system, developed as part of an engineering pre-internship project at **BEIA Consult International**. 

The system is designed to acquire real-world sensor data, process it through a containerized local and cloud pipeline, secure it using a custom blockchain ledger, and visualize it through interactive mobile and web dashboards.

##  Key Features & Architecture
* **Hardware Integration:** Utilizes a physical, enterprise-grade Libelium Smart Agriculture sensor node (BME280) publishing temperature and humidity data via **MQTT** while honoring deep-sleep cycles.
* **Hybrid Data Pipeline:** Employs **Node-RED** (Dockerized) to parse hardware JSON payloads, routing data simultaneously to a time-series cloud database (**InfluxDB**) and a local relational database (**MySQL/XAMPP**).
* **Real-Time Alerting:** Professional **Grafana** dashboards with proactive monitoring rules (e.g., instant zero-delay alerts for temperatures > 30°C).
* **Blockchain Security & Immutability:** A custom Python cryptographic ledger (`blockchain.py`) that hashes incoming payloads (SHA-256) and strictly validates historical chains to prevent data tampering.
* **Network Resilience:** Implemented a Store-and-Forward auto-sync mechanism that buffers data locally during network outages and automatically pushes it to the cloud upon reconnection.
* **Interactive UIs:** * A containerized **Telegram Bot** providing on-demand database querying from any mobile device.
  * A responsive **Streamlit Mobile App** acting as a local Full-Stack dashboard for live metric visualization.
* **Automated Orchestration:** A master batch script (`start_proiect.bat`) that handles the synchronous startup of the local database, VS Code, Docker microservices, and the Streamlit web server in a single click.

##  Technology Stack
* **IoT & Protocols:** Libelium Waspmote, BME280, MQTT
* **Data Processing & Orchestration:** Node-RED, Docker
* **Databases:** MySQL (Local Storage), InfluxDB (Cloud Time-Series)
* **Visualization & UI:** Grafana, Streamlit, Telegram Bot API
* **Backend Language:** Python (Pandas, Hashlib, mysql-connector)

##  How to Run the Ecosystem locally
1. Ensure **Docker Desktop** and **XAMPP** (MySQL) are installed on your machine.
2. Clone this repository:
   ```bash
   git clone [https://github.com/alexandra309/Pre-internship-project.git](https://github.com/alexandra309/Pre-internship-project.git)
Set up your environmental variables by renaming .env.example.txt to .env and adding your database password and Telegram API token.

Run the master orchestration script to start the entire ecosystem automatically:
./start_proiect.bat

Access the Streamlit dashboard on your local network via the Network URL generated in the terminal, or interact with the Telegram bot using the /status command.