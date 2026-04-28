# 🏭 IoT Factory Monitor

> Industrial Gas & Temperature Monitoring System

## 📋 Project Overview

A complete Industrial IoT monitoring system built using
ESP32, MQTT, ThingsBoard, Node-RED, Python and Grafana.

## 🏗️ System Architecture

ESP32 Sensors
│
├──► ThingsBoard (Live Dashboard)
│
└──► HiveMQ Broker
│
├──► Node-RED → Gmail Alert
│
└──► Python → SQLite → Grafana

## ⚡ Features

- Real time sensor monitoring every 5 seconds
- Live dashboard with gauges and graphs
- Automatic Gmail alert when gas exceeds 500ppm
- Historical data stored in SQLite database
- Professional Grafana visualization

## 🛠️ Technologies Used

| Layer | Technology |
|-------|-----------|
| Hardware | ESP32, Gas Sensor, Temperature Sensor |
| Protocol | MQTT (HiveMQ + ThingsBoard) |
| Dashboard | ThingsBoard Cloud |
| Automation | Node-RED |
| Backend | Python, SQLite |
| Visualization | Grafana |

## 📊 Screenshots

### Grafana Dashboard
![Grafana](Screenshots/grafana.png)

### ThingsBoard Dashboard
![ThingsBoard](Screenshots/thingsboard.png)

### Node-RED Flow
![NodeRED](Screenshots/nodered.png)

## 🔧 How to Run

### 1. ESP32
- Open ESP32/esp32_mqtt.ino in Arduino IDE
- Change WiFi credentials and ThingsBoard token
- Upload to ESP32

### 2. Python
```bash
pip install paho-mqtt
cd Python
python iot_database.py
```

### 3. Node-RED
```bash
node-red
```
Import NodeRED/flows.json

### 4. Grafana
- Open http://localhost:3000
- Import dashboard

## 📡 MQTT Details

| Setting | Value |
|---------|-------|
| HiveMQ Broker | broker.hivemq.com |
| ThingsBoard | mqtt.thingsboard.cloud |
| Topic | factory/lokesh/temperature |
| QoS | 0 |

## 👨‍💻 Author

**Kora Lokeswar Reddy**
R&D Engineer | Embedded Systems & IoT
- Email: koralokeswarreddy6423@gmail.com