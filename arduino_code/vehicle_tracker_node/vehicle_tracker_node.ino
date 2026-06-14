/**
 * @file vehicle_tracker_node.ino
 * @brief Production IoT Vehicle Tracking & Theft Prevention Core Node Firmware
 * @target ESP32 NodeMCU (Xtensa LX6)
 */

#include <WiFi.h>
#include <HTTPClient.h>
#include <TinyGPS++.h>

// Network Identity Configuration Parameters
const char* WIFI_SSID     = "WIFI_SSID_PLACEHOLDER";
const char* WIFI_PASSWORD = "WIFI_PASSWORD_PLACEHOLDER";

// Cloud Endpoint Infrastructure Definition (ThingSpeak API Setup)
const char* CLOUD_SERVER  = "http://api.thingspeak.com/update";
const String API_WRITE_KEY = "THINGSPEAK_KEY_PLACEHOLDER";

// Peripheral GPIO Assignment Map
#define GPS_RX_PIN 16
#define GPS_TX_PIN 17
#define RELAY_PIN  25
#define BUZZER_PIN 26
#define LED_PIN    27

// Spatial Boundary Constraints (Geofencing Configurations)
const double HOME_LATITUDE  = 12.971600; // Reference Anchor Latitude
const double HOME_LONGITUDE = 77.594600; // Reference Anchor Longitude
const double ALLOWED_RADIUS_KM = 0.200;  // 200 Meter Containment Boundary

// Structural Core Object Instantiations
TinyGPSPlus gpsEngine;
HardwareSerial gpsSerialPort(2); // Initializing Secondary Hardware Serial Bus

// System State Machine Struct
struct SystemState {
    bool isEngineLocked;
    bool isGeofenceBreached;
    unsigned long lastTransmissionTime;
    const unsigned long telemetryInterval;
} status = {false, false, 0, 15000}; // Throttle cloud writes to 15 seconds

double calculateHaversineDistance(double lat1, double lon1, double lat2, double lon2) {
    double dLat = (lat2 - lat1) * M_PI / 180.0;
    double dLon = (lon2 - lon1) * M_PI / 180.0;
    
    double a = sin(dLat/2) * sin(dLat/2) +
               cos(lat1 * M_PI / 180.0) * cos(lat2 * M_PI / 180.0) * sin(dLon/2) * sin(dLon/2);
    double c = 2 * atan2(sqrt(a), sqrt(1-a));
    return 6371.0 * c; // Earth radius in kilometers
}

void checkRemoteCommands() {
    if (WiFi.status() == WL_CONNECTED) {
        HTTPClient http;
        String fetchUrl = "http://api.thingspeak.com/channels/YOUR_CHANNEL_ID/fields/4/last.txt";
        http.begin(fetchUrl);
        int httpCode = http.GET();
        if (httpCode == 200) {
            String payload = http.getString();
            payload.trim();
            if (payload == "1" && !status.isEngineLocked) {
                status.isEngineLocked = true;
                digitalWrite(RELAY_PIN, LOW);
                Serial.println("[ALERT] Engine Lock Imposed Remotely.");
            } else if (payload == "0" && status.isEngineLocked) {
                status.isEngineLocked = false;
                digitalWrite(RELAY_PIN, HIGH);
                Serial.println("[INFO] Engine Released. Ready to start.");
            }
        }
        http.end();
    }
}

void transmitTelemetryToCloud(double latitude, double longitude, double currentSpeed) {
    if (WiFi.status() != WL_CONNECTED) return;
    
    HTTPClient http;
    http.begin(CLOUD_SERVER);
    http.addHeader("Content-Type", "application/x-www-form-urlencoded");
    
    String postData = "api_key=" + API_WRITE_KEY +
                      "&field1=" + String(latitude, 6) +
                      "&field2=" + String(longitude, 6) +
                      "&field3=" + String(currentSpeed, 2) +
                      "&field5=" + String(status.isGeofenceBreached ? 1 : 0);
                      
    int httpResponseCode = http.POST(postData);
    if (httpResponseCode > 0) {
        Serial.printf("[CLOUD] Transmission complete. Response: %d\n", httpResponseCode);
    } else {
        Serial.printf("[ERROR] Cloud post transmission failed: %s\n", http.errorToString(httpResponseCode).c_str());
    }
    http.end();
}

void setup() {
    Serial.begin(115200);
    gpsSerialPort.begin(9600, SERIAL_8N1, GPS_RX_PIN, GPS_TX_PIN);
    
    pinMode(RELAY_PIN, OUTPUT);
    pinMode(BUZZER_PIN, OUTPUT);
    pinMode(LED_PIN, OUTPUT);
    
    digitalWrite(RELAY_PIN, HIGH); 
    digitalWrite(BUZZER_PIN, LOW);
    digitalWrite(LED_PIN, LOW);
    
    Serial.print("[SYSTEM] Initializing network connectivity connection...");
    WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
    while (WiFi.status() != WL_CONNECTED) {
        delay(500);
        Serial.print(".");
    }
    Serial.println("\n[SYSTEM] Network connected successfully.");
}

void loop() {
    while (gpsSerialPort.available() > 0) {
        gpsEngine.encode(gpsSerialPort.read());
    }
    
    if (gpsEngine.location.isUpdated()) {
        double currentLatitude  = gpsEngine.location.lat();
        double currentLongitude = gpsEngine.location.lng();
        double speedKmph        = gpsEngine.speed.kmph();
        
        double currentDistanceDelta = calculateHaversineDistance(
            currentLatitude, currentLongitude, HOME_LATITUDE, HOME_LONGITUDE
        );
        
        if (currentDistanceDelta > ALLOWED_RADIUS_KM) {
            status.isGeofenceBreached = true;
            digitalWrite(BUZZER_PIN, HIGH);
            digitalWrite(LED_PIN, HIGH);
            Serial.printf("[WARNING] Geofence Breach Active! Distance Delta: %.3f KM\n", currentDistanceDelta);
        } else {
            status.isGeofenceBreached = false;
            digitalWrite(BUZZER_PIN, LOW);
            digitalWrite(LED_PIN, LOW);
        }
        
        if (millis() - status.lastTransmissionTime >= status.telemetryInterval) {
            transmitTelemetryToCloud(currentLatitude, currentLongitude, speedKmph);
            checkRemoteCommands();
            status.lastTransmissionTime = millis();
        }
    }
}\n