#include <WiFi.h>
#include <PubSubClient.h>

// ==============================
// CHANGE THESE
// ==============================
const char* ssid       = "Megha Smart";
const char* password   = "Megha@9000";
const char* tb_token   = "OVJKbcSJjCSw6COhHcX6";

// ==============================
// ThingsBoard Settings
// ==============================
const char* tb_server  = "mqtt.thingsboard.cloud";
const int   tb_port    = 1883;
const char* tb_topic   = "v1/devices/me/telemetry";

// ==============================
// HiveMQ Settings
// (Node-RED + Python use this)
// ==============================
const char* hive_server = "broker.hivemq.com";
const int   hive_port   = 1883;
const char* hive_topic  = "factory/lokesh/temperature";

// ==============================
// Two Separate Clients
// ==============================
WiFiClient   tbClient;
WiFiClient   hiveClient;
PubSubClient tbMQTT(tbClient);
PubSubClient hiveMQTT(hiveClient);

// ==============================
// Connect WiFi
// ==============================
void connectWiFi() {
  Serial.print("Connecting to WiFi");
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("");
  Serial.println("✅ WiFi Connected!");
  Serial.print("IP: ");
  Serial.println(WiFi.localIP());
}

// ==============================
// Connect ThingsBoard
// ==============================
void connectThingsBoard() {
  while (!tbMQTT.connected()) {
    Serial.print("Connecting to ThingsBoard...");
    if (tbMQTT.connect("ESP32_TB_Lokesh", tb_token, NULL)) {
      Serial.println("✅ ThingsBoard Connected!");
    } else {
      Serial.print("❌ Failed. Error: ");
      Serial.println(tbMQTT.state());
      Serial.println("Retrying in 3 seconds...");
      delay(3000);
    }
  }
}

// ==============================
// Connect HiveMQ
// ==============================
void connectHiveMQ() {
  while (!hiveMQTT.connected()) {
    Serial.print("Connecting to HiveMQ...");
    String clientId = "ESP32_Hive_" + String(random(9999));
    if (hiveMQTT.connect(clientId.c_str())) {
      Serial.println("✅ HiveMQ Connected!");
    } else {
      Serial.print("❌ Failed. Error: ");
      Serial.println(hiveMQTT.state());
      Serial.println("Retrying in 3 seconds...");
      delay(3000);
    }
  }
}

// ==============================
// Setup
// ==============================
void setup() {
  Serial.begin(115200);
  delay(1000);

  // Connect WiFi first
  connectWiFi();

  // Setup both brokers
  tbMQTT.setServer(tb_server, tb_port);
  hiveMQTT.setServer(hive_server, hive_port);

  // Connect both brokers
  connectThingsBoard();
  connectHiveMQ();

  Serial.println("");
  Serial.println("🚀 All Connected! Starting data transmission...");
  Serial.println("================================================");
}

// ==============================
// Loop
// ==============================
void loop() {
  // Keep ThingsBoard connection alive
  if (!tbMQTT.connected()) {
    Serial.println("ThingsBoard disconnected! Reconnecting...");
    connectThingsBoard();
  }

  // Keep HiveMQ connection alive
  if (!hiveMQTT.connected()) {
    Serial.println("HiveMQ disconnected! Reconnecting...");
    connectHiveMQ();
  }

  tbMQTT.loop();
  hiveMQTT.loop();

  // ==============================
  // Read Sensor Values
  // Replace these with real sensor
  // readings when you have hardware
  // ==============================
  float temperature = 25.0 + random(0, 200) / 10.0;
  float gas_level   = 300  + random(0, 300);
  float oxygen      = 19.0 + random(0, 20)  / 10.0;

  // ==============================
  // Build JSON Payload
  // ==============================
  String payload = "{";
  payload += "\"temperature\":"  + String(temperature, 1) + ",";
  payload += "\"gas_level\":"    + String(gas_level, 0)   + ",";
  payload += "\"oxygen\":"       + String(oxygen, 1);
  payload += "}";

  // ==============================
  // Publish to ThingsBoard
  // ==============================
  if (tbMQTT.publish(tb_topic, payload.c_str())) {
    Serial.println("📊 ThingsBoard ✅ : " + payload);
  } else {
    Serial.println("📊 ThingsBoard ❌ : Failed to publish");
  }

  // ==============================
  // Publish to HiveMQ
  // (Node-RED + Python receive this)
  // ==============================
  if (hiveMQTT.publish(hive_topic, payload.c_str())) {
    Serial.println("📡 HiveMQ      ✅ : " + payload);
  } else {
    Serial.println("📡 HiveMQ      ❌ : Failed to publish");
  }

  Serial.println("------------------------------------------------");

  delay(5000); // Send every 5 seconds
}