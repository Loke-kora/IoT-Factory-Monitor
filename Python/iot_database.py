import paho.mqtt.client as mqtt
import json
import sqlite3
from datetime import datetime

# ==============================
# MQTT Settings
# ==============================
BROKER = "broker.hivemq.com"
PORT   = 1883
TOPIC  = "factory/lokesh/temperature"

# ==============================
# Setup Database
# ==============================
def setup_database():
    # Create or connect to database file
    conn = sqlite3.connect("sensor_data.db")
    cursor = conn.cursor()
    
    # Create table if not exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp   TEXT NOT NULL,
            temperature REAL NOT NULL,
            gas_level   REAL NOT NULL,
            oxygen      REAL NOT NULL,
            status      TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()
    print("✅ Database ready — sensor_data.db created!")

# ==============================
# Save Reading to Database
# ==============================
def save_to_database(timestamp, temperature, gas_level, oxygen, status):
    conn = sqlite3.connect("sensor_data.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO sensor_readings 
        (timestamp, temperature, gas_level, oxygen, status)
        VALUES (?, ?, ?, ?, ?)
    """, (timestamp, temperature, gas_level, oxygen, status))
    
    conn.commit()
    
    # Get total records saved
    cursor.execute("SELECT COUNT(*) FROM sensor_readings")
    total = cursor.fetchone()[0]
    
    conn.close()
    return total

# ==============================
# When Connected to Broker
# ==============================
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to HiveMQ Broker!")
        client.subscribe(TOPIC)
        print(f"📡 Subscribed to: {TOPIC}")
        print("⏳ Waiting for ESP32 data...\n")
    else:
        print(f"❌ Connection failed. Code: {rc}")

# ==============================
# When Message Received
# ==============================
def on_message(client, userdata, msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Decode and parse
    raw  = msg.payload.decode("utf-8")
    data = json.loads(raw)
    
    temperature = data["temperature"]
    gas_level   = data["gas_level"]
    oxygen      = data["oxygen"]
    
    # Determine status
    if gas_level > 500:
        status = "DANGER"
    elif gas_level > 400:
        status = "WARNING"
    else:
        status = "NORMAL"
    
    # Print to terminal
    print(f"⏰ Time        : {timestamp}")
    print(f"🌡️  Temperature : {temperature} °C")
    print(f"💨  Gas Level  : {gas_level} ppm")
    print(f"🫁  Oxygen     : {oxygen} %")
    print(f"⚡  Status     : {status}")
    
    # Save to database
    total = save_to_database(
        timestamp, temperature,
        gas_level, oxygen, status
    )
    print(f"🗄️  Saved! Total records in DB: {total}")
    print("-" * 40)

# ==============================
# Main
# ==============================
setup_database()

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

print("🔌 Connecting to broker...")
client.connect(BROKER, PORT, 60)
client.loop_forever()