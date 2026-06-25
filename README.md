# IoT Telemetry & Monitoring System

## Overview
This repository contains the software architecture for an end-to-end IoT telemetry and monitoring system, developed as part of a Pre-internship engineering project. The system is designed to ingest, process, store, and visualize sensor data (temperature and humidity) using a hybrid cloud-local approach, providing real-time alerting and on-demand mobile interrogation.

## System Architecture

The current data pipeline consists of the following integrated components:
* **Data Generation:** A Python script currently simulating sensor data (acting as a placeholder for a physical sensor node).
* **Message Broker:** An MQTT broker responsible for transmitting the JSON payloads.
* **Data Pipeline:** **Node-RED** processes the incoming MQTT streams, parses the data, and splits the flow for cloud and local storage.
* **Cloud Visualization & Alerting:** **InfluxDB** stores time-series data in the cloud, while a **Grafana** dashboard provides real-time visualization and an automated alerting system (e.g., triggering alerts when temperatures exceed predefined thresholds).
* **Local Storage Backup:** A local **MySQL** database (managed via XAMPP) acts as a secure local repository for all telemetry data.
* **Mobile Interface:** A **Telegram Chatbot** built with Python (`pyTelegramBotAPI`). The bot securely queries the local MySQL database on-demand and returns the latest sensor metrics directly to a mobile device.

## Prerequisites

To run this project locally, you need the following installed:
* [Python 3.x](https://www.python.org/)
* [Node-RED](https://nodered.org/)
* [XAMPP](https://www.apachefriends.org/) (for MySQL)
* An active Telegram account (to interact with the Bot)

## Installation & Setup

### 1. Database Setup
1. Start the MySQL module from the XAMPP Control Panel.
2. Create a database named `prepractica`.
3. Create a table named `senzori` with columns: `id` (Auto Increment), `temperatura`, and `umiditate`.

### 2. Python Environment & Telegram Bot
1. Clone this repository.
2. Install the required Python dependencies:
   ```bash
   pip install pyTelegramBotAPI mysql-connector-python python-dotenv
