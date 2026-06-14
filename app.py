#!/usr/bin/env python3
"""
@file app.py
@brief Enterprise IoT Vehicle Tracking & Theft Prevention Live Streamlit Dashboard
"""

import streamlit as st
import pandas as pd
import numpy as np
import time
import math
from datetime import datetime

# Page Configuration Layout (AI Cyberpunk Dark Theme Setup)
st.set_page_config(
    page_title="Neural-Link Telematics Core",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom High-Tech CSS Styling Injector
st.markdown("""
    <style>
    /* Main Background & Text Color Tweaks */
    .stApp { background-color: #0B0F19; color: #E2E8F0; }
    
    /* Sidebar styling customizations */
    section[data-testid="stSidebar"] { background-color: #0D1527 !important; border-right: 1px solid #243249; }
    
    /* High-tech Action Buttons Style */
    .stButton>button { 
        background: linear-gradient(135deg, #00F2FE 0%, #4FACFE 100%); 
        color: #0B0F19 !important; 
        font-weight: bold !important; 
        border-radius: 6px !important; 
        border: none !important;
        transition: all 0.3s ease;
    }
    .stButton>button:hover { 
        transform: translateY(-2px);
        box-shadow: 0px 4px 15px rgba(0, 242, 254, 0.4);
    }
    
    /* Telematics Grid Metric Cards styling */
    .metric-card { 
        background-color: #1A2333; 
        padding: 22px; 
        border-radius: 8px; 
        border: 1px solid #243249;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Reference Base Anchors 
HOME_LAT = 12.971600
HOME_LON = 77.594600
GEOFENCE_RADIUS_M = 200.0

def calculate_distance(lat1, lon1, lat2, lon2):
    """Computes high-accuracy surface distance using the Haversine formula."""
    r = 6371000.0  # Earth's radius in meters
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(delta_phi / 2.0) ** 2 + \
        math.cos(phi1) * math.cos(phi2) * \
        math.sin(delta_lambda / 2.0) ** 2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return r * c

def generate_mock_coordinate(base_lat, base_lon, meters_east, meters_north):
    """Calculates destination coordinates given linear physical offsets in meters."""
    lat_offset = meters_north / 111111.0
    lon_offset = meters_east / (111111.0 * math.cos(math.radians(base_lat)))
    return base_lat + lat_offset, base_lon + lon_offset

# --- SIDEBAR: SYSTEM CONTROLS & DEVICE INVENTORY ---
st.sidebar.markdown("<h2 style='color: #00F2FE;'>⚡ NODE MATRIX</h2>", unsafe_allow_html=True)

# Target Asset Node Selection Profile Dropdown
active_asset = st.sidebar.selectbox(
    "SELECT TARGET FLEET NODE:",
    ["ESP32-ASSET-01 (Primary Luxury Sedan)", "ESP32-ASSET-02 (Logistics Cargo Truck)"]
)

st.sidebar.markdown("---")

# Maintain Relay Circuit State Machine via Session States
if 'engine_locked' not in st.session_state:
    st.session_state.engine_locked = False

st.sidebar.markdown("### 🔐 IGNITION OVERRIDE CAPABILITIES")
if st.session_state.engine_locked:
    st.sidebar.error("❌ ENGINE IMMOBILIZED CIRCUITS BROKEN")
    if st.sidebar.button("🔓 TRANSMIT SECURE UNLOCK COMMAND"):
        st.session_state.engine_locked = False
        st.toast("Authorization Verified. Remote Over-The-Air Relay Reset Command Transmitted.", icon="✅")
        st.rerun()
else:
    st.sidebar.success("🟢 ENGINE RUNNING CIRCUITS STABLE")
    if st.sidebar.button("🚨 TRANSMIT ENGINE LOCKDOWN COMMAND"):
        st.session_state.engine_locked = True
        st.toast("Immobilizer Protocols Dispatched. Core Ignition Relay Isolated.", icon="🚨")
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("### 📈 HARDWARE HEALTH DIAGNOSTICS")
st.sidebar.caption("Network Latency Ping: `14ms`")
st.sidebar.caption("ESP32 VCC Supply Line: `3.28V`")
st.sidebar.caption("GPS Satellites Locked: `1 active Pins`")

# --- MAIN DASHBOARD INTERFACE CORE ---
st.markdown("<h1 style='color: #00F2FE; text-align: center; margin-bottom: 0px;'>⚡ NEURAL-LINK TELEMATICS HUB</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #718096; font-size: 15px;'>Real-Time Enterprise IoT Fleet Tracking & Theft Mitigation Platform</p>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# Complete Telematics Phase Array Simulation Core Datasets
simulation_phases = [
    (0, 0, 0.0, "Vehicle Stationary - Safe Station Base Anchor"),
    (45, 35, 28.2, "Normal Route Transit - Local Operational Environs"),
    (115, 95, 54.4, "Outbound Flight Vector - Approaching Virtual Boundaries"),
    (225, 195, 82.6, "ALERT: CRITICAL BREACH - GEOFENCE BOUNDARY RADIAL VIOLATION"),
    (410, 360, 112.5, "SECURITY OVERRIDE TERMINATION - EMERGENCY RECOVERY TRACK")
]

if 'step' not in st.session_state:
    st.session_state.step = 0

# Extract Current Active Telemetry Step Packet
east_m, north_m, current_speed, profile_label = simulation_phases[st.session_state.step]

# Compute Dynamic Geographic Multipliers
v_lat, v_lon = generate_mock_coordinate(HOME_LAT, HOME_LON, east_m, north_m)
distance_delta = calculate_distance(HOME_LAT, HOME_LON, v_lat, v_lon)
is_breached = distance_delta > GEOFENCE_RADIUS_M

# --- TOP LAYER: 4-COLUMN CRITICAL INSIGHT METRIC CARDS ---
m_col1, m_col2, m_col3, m_col4 = st.columns(4)

with m_col1:
    st.markdown(f"""
    <div class='metric-card'>
        <span style='color:#718096; font-size:12px; font-weight:bold;'>VELOCITY SPEED</span>
        <h2 style='color:#00F2FE; margin:10px 0 0 0;'>{current_speed} <span style='font-size:16px; color:#E2E8F0;'>km/h</span></h2>
    </div>
    """, unsafe_allow_html=True)

with m_col2:
    st.markdown(f"""
    <div class='metric-card'>
        <span style='color:#718096; font-size:12px; font-weight:bold;'>RADIAL DISPLACEMENT</span>
        <h2 style='color:#E2E8F0; margin:10px 0 0 0;'>{distance_delta:.1f} <span style='font-size:16px; color:#718096;'>meters</span></h2>
    </div>
    """, unsafe_allow_html=True)

with m_col3:
    status_label_str = "<span style='color:#FF007F; font-weight:bold;'>ZONE BREACHED</span>" if is_breached else "<span style='color:#39FF14; font-weight:bold;'>SECURED BOUNDS</span>"
    st.markdown(f"""
    <div class='metric-card'>
        <span style='color:#718096; font-size:12px; font-weight:bold;'>VIRTUAL GEOFENCE STATUS</span>
        <h2 style='margin:10px 0 0 0;'>{status_label_str}</h2>
    </div>
    """, unsafe_allow_html=True)

with m_col4:
    relay_label_str = "<span style='color:#FF007F; font-weight:bold;'>OPEN (POWER CUT)</span>" if (st.session_state.engine_locked or is_breached) else "<span style='color:#39FF14; font-weight:bold;'>CLOSED (STABLE)</span>"
    st.markdown(f"""
    <div class='metric-card'>
        <span style='color:#718096; font-size:12px; font-weight:bold;'>IGNITION RELAY COIL</span>
        <h2 style='margin:10px 0 0 0;'>{relay_label_str}</h2>
    </div>
    """, unsafe_allow_html=True)

# EMERGENCY INTERCEPT COMMAND NOTIFICATION HEADERS
if is_breached or st.session_state.engine_locked:
    st.markdown("<br>", unsafe_allow_html=True)
    st.error(f"🚨 **CRITICAL INCIDENT MITIGATION INCIDENT CONTROL TERMINAL INTERCEPT ACTIVE:** Engine Lockdown Protocols Imposed on {active_asset}.")

# --- MIDDLE LAYER: LIVE GEOLOCATION MAP SCALES ---
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("<h3 style='color:#E2E8F0;'>🗺️ MAP RADAR SPATIAL POSITION FEED</h3>", unsafe_allow_html=True)

# Pack position vectors inside dataframes for Streamlit maps ingestion engines
map_dataframe = pd.DataFrame({'latitude': [v_lat], 'longitude': [v_lon]})
st.map(map_dataframe, zoom=16, size=25, use_container_width=True)

# --- LOWER LAYER: HISTORICAL PROFILE DATA RENDERING ---
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("<h3 style='color:#E2E8F0;'>📈 LIVE TELEMETRY LOG SENSOR TRENDS</h3>", unsafe_allow_html=True)

# Generate list of elements tracking back speed histories
historical_speed_list = [phase[2] for phase in simulation_phases[:st.session_state.step+1]]
historical_dataframe = pd.DataFrame(historical_speed_list, columns=["Registered Speed (km/h)"])
st.area_chart(historical_dataframe, use_container_width=True)

# --- SYSTEM CLOCK TIME AND CONTROLS TRIGGER MATRIX TICKERS ---
st.markdown("---")
ctrl_col1, ctrl_col2 = st.columns([1, 4])

with ctrl_col1:
    if st.button("🔄 PROCESS NEXT SYSTEM TICK"):
        st.session_state.step = (st.session_state.step + 1) % len(simulation_phases)
        st.rerun()

with ctrl_col2:
    st.markdown(f"<div style='padding-top:6px; color:#A0AEC0;'><b>Active Sensor Telematics String Payload:</b> <code>{profile_label}</code></div>", unsafe_allow_html=True)