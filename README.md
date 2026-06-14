# ⚡ IoT Vehicle Tracking & Theft Prevention System (Neural-Link Telematics Core)

[![Platform](https://img.shields.io/badge/Platform-ESP32%20%7C%20Python%203.12-blue?style=for-the-badge&logo=microelectronics)](https://github.com/)
[![Framework](https://img.shields.io/badge/UI%20Framework-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](https://opensource.org/licenses/MIT)

An enterprise-grade, edge-to-cloud vehicle telematics and anti-theft asset control hub. Powered by an ESP32 edge microcontroller layer interfacing with a high-sensitivity global satellite position receiver, this ecosystem delivers live coordinate parsing, local Haversine perimeter fencing analytics, real-time visual streams, and secure over-the-air ignition circuit demobilization switches.



---

## 📌 Problem Statement
Modern commercial logistics and consumer automotive transport assets are exposed to increasingly sophisticated theft techniques capable of bypassing traditional mechanical locking pins. Furthermore, fleet managers face visibility gaps regarding off-route deviations, unverified route operational metrics, and delayed safety monitoring data.

This project delivers a high-fidelity, low-latency telematics resolution pipeline. By shifting spatial computations directly to the edge, the infrastructure processes location trajectories instantly, alerts drivers locally via loud alarm triggers, updates real-time analytics dashboards, and provides remote over-the-air engine demobilization switches to immediately freeze stolen vehicles.

---

## ✨ System Features
- **Real-Time NMEA Ingestion Core:** Decodes raw asynchronous geographic satellite streams into localized floating-point metrics.
- **Edge Boundary Fencing Engine:** Computes immediate displacement changes from base stations using the high-accuracy Haversine formula.
- **OTA Ignition Immobilization:** Empowers operators to pass digital logic break commands directly to a low-side physical isolation relay circuit.
- **Deep-Tech Data Visualization:** Features a comprehensive, dual-axis dark-mode analytics chart mapping out coordinate paths and speed metrics.
- **Sleek Streamlit Fleet Portal:** A premium web application interface complete with interactive map radars, metric dashboards, and hardware diagnostic reporting panels.

---

## 📂 Industrial Repository Architecture
```text
IoT-Vehicle-Tracking-Theft-Prevention-System/
│
├── arduino_code/
│   └── vehicle_tracker_node/
│       └── vehicle_tracker_node.ino  # Production ESP32 Microcontroller Core Firmware
│
├── python_simulation/
│   └── sim_config.json               # Modular reference parameter arrays
│
├── data/
│   └── telemetry_logs.csv            # Append-only persistent local transaction log ledger
│
├── outputs/
│   ├── dashboard_analytics.png       # Auto-rendered static cyberpunk analysis chart
│   └── route_history_report.pdf      # Automated production tracking compliance report
│
├── app.py                            # Sleek Web App Interactive Dashboard Portal 
├── main.py                           # High-Fidelity Local Simulation Hub & Chart Engine
├── requirements.txt                  # Python dependencies management blueprint index
└── README.md                         # Main portfolio platform landing index documentation