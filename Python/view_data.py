import sqlite3

# Connect to database
conn = sqlite3.connect("sensor_data.db")
cursor = conn.cursor()

# Get all records
cursor.execute("""
    SELECT * FROM sensor_readings
    ORDER BY id DESC
    LIMIT 20
""")

rows = cursor.fetchall()

# Print nicely
print("=" * 70)
print(f"{'ID':<5} {'TIMESTAMP':<22} {'TEMP':<8} {'GAS':<8} {'O2':<8} {'STATUS'}")
print("=" * 70)

for row in rows:
    id, timestamp, temp, gas, oxygen, status = row
    
    # Add emoji based on status
    if status == "DANGER":
        emoji = "🚨"
    elif status == "WARNING":
        emoji = "⚠️"
    else:
        emoji = "✅"
    
    print(f"{id:<5} {timestamp:<22} {temp:<8} {gas:<8} {oxygen:<8} {emoji} {status}")

print("=" * 70)

# Summary
cursor.execute("SELECT COUNT(*) FROM sensor_readings")
total = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM sensor_readings WHERE status='DANGER'")
dangers = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM sensor_readings WHERE status='WARNING'")
warnings = cursor.fetchone()[0]

cursor.execute("SELECT AVG(temperature) FROM sensor_readings")
avg_temp = cursor.fetchone()[0]

cursor.execute("SELECT MAX(gas_level) FROM sensor_readings")
max_gas = cursor.fetchone()[0]

print(f"\n📊 SUMMARY")
print(f"Total Records  : {total}")
print(f"Normal Readings: {total - dangers - warnings}")
print(f"Warning Alerts : {warnings}")
print(f"Danger Alerts  : {dangers}")
print(f"Avg Temperature: {avg_temp:.1f} °C")
print(f"Max Gas Level  : {max_gas} ppm")

conn.close()