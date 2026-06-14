# IoT-Enabled Smart Agriculture Monitoring System
### Industrial Cyber-Physical Telemetry Platform & Automated Resource Orchestration Node

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit App](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)](https://streamlit.io/)
[![Framework](https://img.shields.io/badge/Framework-Embedded%20C%2B%2B-green.svg)](https://en.cppreference.com/)
[![License](https://img.shields.io/badge/License-MIT-black.svg)](https://opensource.org/licenses/MIT)

## 📌 Project Overview
This project is an enterprise-grade, end-to-end Cyber-Physical IoT Platform designed for precision agriculture and smart microclimate automation. The platform features an **ESP32 microcontroller architecture** designed for local sensing alongside an **asynchronous, object-oriented Python emulation engine**. 

To deliver actionable insights, the system streams live environmental metrics to an industrial **SCADA-style web app dashboard** built with **Streamlit** and **Plotly**, displaying real-time time-series telemetry analytics and supporting manual actuator override capabilities.

---

## ⚡ Core Engineering Highlights & Design Patterns

### 1. Automated Edge Control Matrix (Hysteresis Logic)
Rather than executing primitive binary threshold switching (which induces mechanical relay chatter and damages high-current water pumps), the system implements a **dual-boundary Hysteresis Controller Matrix**. 
* **Irrigation Threshold:** Actuator engages exclusively when soil moisture drops below a critical threshold (**< 35%**).
* **Saturation Threshold:** Actuator remains locked in an active state until soil matrix saturation safely reaches upper optimal levels (**> 65%**).

### 2. Multi-threaded Asynchronous Telemetry Pipelines
To protect critical local monitoring routines from network latency drops, the telemetry engine isolates data ingestion tasks using Python’s **`threading` architecture**. Cloud payload serialization and handshake procedures targeting remote REST APIs operate continuously on an un-blocking background thread worker, maintaining execution loop speeds even during connectivity loss.

### 3. Singleton Architectural Design Pattern
The runtime processing engine uses the **Singleton Design Pattern** via a thread-safe static instantiation allocation matrix. This guarantees that only one active execution core manages the machine state loops simultaneously, preventing memory leaks, variable corruption, and duplicate file I/O operations.

### 4. Resilient Local Data Ledger
During network blackouts, the edge layer automatically shifts to a local fallback state. Telemetry snapshots are formatted into structural tables and appended sequentially to a local time-series data ledger (`.csv`), ensuring comprehensive historical tracking arrays are preserved.

---

## 🛠️ System Architecture

```text
+------------------------------------------------------------------------+
|                               FIELD LAYER                              |
|                                                                        |
|  [Capacitive Moisture]    [DHT22 Temp/Hum]        [LDR Light Sensor]   |
|         │                        │                        │            |
|         ▼ (Analog ADC)           ▼ (Digital Single-Wire)  ▼ (Analog)   |
|  +──────────────────────────────────────────────────────────────────+  |
|  │                 ESP32 CORE EDGE CONTROL ENGINE                   │  |
|  │                                                                  │  |
|  │   * Edge Rules: If Moisture < 35% -> Engage Pump (GPIO 25)       │  |
|  │   * Fallback Layer: Local Time-Series Data Ledger (.csv)         │  |
|  +──────────────────────────────────────────────────────────────────+  |
|         │                                      │                       |
|         ▼ (GPIO Relay Output)                  ▼ (Asynchronous Thread) |
|  [5V Optocoupled Relay]                [Secure Network API Gateways]   |
|         │                                      │                       |
|         ▼                                      ▼                       |
|  [12V Peristaltic Pump]               [Streamlit Industrial SCADA UI]  |
+------------------------------------------------------------------------+