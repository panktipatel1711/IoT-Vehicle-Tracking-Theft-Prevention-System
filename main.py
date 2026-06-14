#!/usr/bin/env python3
"""
@file main.py
@brief Advanced Cyberpunk-Themed IoT Vehicle Tracking Analytics Hub & Simulation Engine
"""

import os
import csv
import time
import math
import requests
from datetime import datetime
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# Configuration Parameters
THINGSPEAK_WRITE_URL = "http://api.thingspeak.com/update"
WRITE_API_KEY = "YOUR_API_KEY_HERE"

HOME_LAT = 12.971600
HOME_LON = 77.594600
GEOFENCE_RADIUS_M = 200.0

# Initialize Workspace Directories
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

CSV_FILE_PATH = "data/telemetry_logs.csv"
VISUALIZATION_PATH = "outputs/dashboard_analytics.png"

def calculate_distance(lat1, lon1, lat2, lon2):
    """Computes high-accuracy surface distance using the Haversine formula."""
    r = 6371000.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(delta_phi / 2.0) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2.0) ** 2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return r * c

def generate_mock_coordinate(base_lat, base_lon, meters_east, meters_north):
    """Calculates latitude/longitude coordinates from baseline meter displacements."""
    lat_offset = meters_north / 111111.0
    lon_offset = meters_east / (111111.0 * math.cos(math.radians(base_lat)))
    return base_lat + lat_offset, base_lon + lon_offset

def append_telemetry_to_csv(timestamp, lat, lon, speed, status, alert_type):
    """Maintains an append-only transaction ledger of all telemetry events."""
    file_exists = os.path.isfile(CSV_FILE_PATH)
    with open(CSV_FILE_PATH, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Timestamp", "Latitude", "Longitude", "Speed (km/h)", "Status", "Alert Type"])
        writer.writerow([timestamp, f"{lat:.6f}", f"{lon:.6f}", f"{speed:.2f}", status, alert_type])

def generate_analytics_dashboard(timestamps, latitudes, longitudes, speeds, distances):
    """Generates a professional cyberpunk sci-fi dual-axis dashboard."""
    print("[INFO] Rendering next-gen AI-styled analytics dashboards...")
    
    # Define Core Cyberpunk Palette Colors
    BG_DARK = '#0B0F19'       # Deep Space Black/Blue
    CARD_BG = '#1A2333'       # Deep Charcoal Card Layer
    TEXT_MAIN = '#E2E8F0'     # Frost White
    ACCENT_CYAN = '#00F2FE'   # Neon Cyan Glow
    ACCENT_PINK = '#FF007F'   # Neon Pink Alert
    GRID_COLOR = '#243249'    # Subtle Grid Tech Lines
    
    # Establish overall canvas theme configurations
    plt.rcParams['text.color'] = TEXT_MAIN
    plt.rcParams['axes.labelcolor'] = TEXT_MAIN
    plt.rcParams['xtick.color'] = TEXT_MAIN
    plt.rcParams['ytick.color'] = TEXT_MAIN
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.5), facecolor=BG_DARK)
    fig.suptitle('⚡ NEURAL-LINK VEHICLE TELEMATICS CONTROL HUB ⚡', fontsize=16, fontweight='bold', color=ACCENT_CYAN, y=0.96)

    # ---- POSITIONING SKINS AND INTERFACES ----
    for ax in [ax1, ax2]:
        ax.set_facecolor(CARD_BG)
        ax.grid(True, color=GRID_COLOR, linestyle='-', linewidth=0.8)
        for spine in ax.spines.values():
            spine.set_color(ACCENT_CYAN)
            spine.set_linewidth(1.2)

    # ---- CHART 1: SPATIAL ROUTE MAP & GLOWING GEOFENCE ----
    # Plot Trajectory Path Line with Neon Cyan Glow Effect
    ax1.plot(longitudes, latitudes, color=ACCENT_CYAN, linestyle='-', linewidth=3, zorder=3, label='Active Track Route')
    ax1.plot(longitudes, latitudes, color=ACCENT_CYAN, alpha=0.3, linewidth=8, zorder=2) # Glow shadow Layer
    
    # Base Anchor System Core Marker
    ax1.scatter(HOME_LON, HOME_LAT, color='#FFFF00', s=180, marker='*', zorder=6, edgecolors='black', label='Safe Station Base')
    
    # Generate Geofence Loop Boundary Orbit
    theta = [i * 2 * math.pi / 100 for i in range(101)]
    lat_radius = GEOFENCE_RADIUS_M / 111111.0
    lon_radius = GEOFENCE_RADIUS_M / (111111.0 * math.cos(math.radians(HOME_LAT)))
    circle_lats = [HOME_LAT + lat_radius * math.sin(t) for t in theta]
    circle_lons = [HOME_LON + lon_radius * math.cos(t) for t in theta]
    ax1.plot(circle_lons, circle_lats, color=ACCENT_PINK, linestyle='--', linewidth=2, label='Geofence Perimeter (200m)')
    
    # Process and color-code breach exceptions 
    for i in range(len(distances)):
        if distances[i] > GEOFENCE_RADIUS_M:
            ax1.scatter(longitudes[i], latitudes[i], color=ACCENT_PINK, s=120, zorder=5, edgecolors=TEXT_MAIN, marker='X')
        else:
            ax1.scatter(longitudes[i], latitudes[i], color='#39FF14', s=80, zorder=4, edgecolors='black') # Neon Green Safe Dots
            
    ax1.set_title('Neural Spatial Tracking Canvas', fontsize=13, fontweight='bold', color=ACCENT_CYAN, pad=12)
    ax1.set_xlabel('Longitude Coordinate Axes', fontsize=10, labelpad=8)
    ax1.set_ylabel('Latitude Coordinate Axes', fontsize=10, labelpad=8)
    ax1.legend(loc='best', facecolor=BG_DARK, edgecolor=ACCENT_CYAN)
    ax1.ticklabel_format(useOffset=False)

    # ---- CHART 2: VELOCITY METRIC HISTOGRAM TUNNEL ----
    short_labels = [t.split()[1] for t in timestamps]
    
    # Using the clean hex string variable directly to avoid object type complaints
    bars = ax2.bar(short_labels, speeds, color=CARD_BG, edgecolor=ACCENT_CYAN, linewidth=1.5, width=0.45, label='Telemetry Ground Speed', zorder=3)
    
    # Apply soft color mapping blocks based on speeding levels
    for idx, bar in enumerate(bars):
        if speeds[idx] > 60:
            bar.set_edgecolor(ACCENT_PINK)
            bar.set_facecolor('#4A122C') # Dark transparent pink fill block
        else:
            bar.set_facecolor('#0F3746') # Dark transparent cyan fill block

    # Overlay Line Trajectory Graph
    ax2.plot(short_labels, speeds, color=ACCENT_CYAN, marker='o', linewidth=2, markersize=6, zorder=4)
    
    ax2.set_title('Velocity Log Over Time Matrix', fontsize=13, fontweight='bold', color=ACCENT_CYAN, pad=12)
    ax2.set_xlabel('Time Markers Log Frame (HH:MM:SS)', fontsize=10, labelpad=8)
    ax2.set_ylabel('Velocity Scale Index (km/h)', fontsize=10, labelpad=8)
    ax2.set_ylim(0, max(speeds) + 25)
    ax2.legend(loc='best', facecolor=BG_DARK, edgecolor=ACCENT_CYAN)
    
    plt.tight_layout()
    plt.savefig(VISUALIZATION_PATH, dpi=300, facecolor=BG_DARK)
    print(f"[SUCCESS] Deep-Tech Visual Dashboard generated and saved to: {VISUALIZATION_PATH}")
    plt.show()

def generate_pdf_report():
    """Generates a polished corporate executive PDF tracking report."""
    pdf_path = "outputs/route_history_report.pdf"
    doc = SimpleDocTemplate(pdf_path, pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle', parent=styles['Heading1'], fontSize=22, textColor=colors.HexColor("#1A365D"), spaceAfter=15
    )
    
    story.append(Paragraph("IoT Vehicle Tracking & Theft Prevention System", title_style))
    story.append(Paragraph(f"Historical Route Analytics Log - Generated {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
    story.append(Spacer(1, 20))
    
    table_data = [["Timestamp", "Latitude", "Longitude", "Speed", "Status", "Alert"]]
    if os.path.isfile(CSV_FILE_PATH):
        with open(CSV_FILE_PATH, mode='r') as file:
            reader = csv.reader(file)
            next(reader)
            for row in list(reader)[-15:]:
                table_data.append(row)
                
    report_table = Table(table_data, colWidths=[130, 70, 70, 50, 70, 100])
    report_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1A365D")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E0")),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F7FAFC")]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(report_table)
    doc.build(story)
    print(f"[INFO] Technical Executive PDF generated at: {pdf_path}")

def run_simulation_pipeline():
    print("=====================================================================")
    print(" ⚡ CYBERPUNK TELEMETRY INTERFACE RUNNING...                        ")
    print("=====================================================================")
    
    simulation_phases = [
        (0, 0, 0.0, "Vehicle Stationary - Dock Security Frame"),
        (45, 35, 28.2, "Normal Route Transit - Core Zone Encryption"),
        (115, 90, 52.4, "Outbound Deviation - Reaching Outer Edges"),
        (225, 190, 78.6, "ALERT CORE ENGINE CRITICAL - GEOFENCE BREACH EXCEPTION"),
        (390, 350, 104.1, "SYSTEM OVERRIDE LOCKDOWN - VEHICLE RECOVERY SEQUENCE")
    ]
    
    timestamps, latitudes, longitudes, speeds, distances = [], [], [], [], []
    
    for east_offset, north_offset, current_speed, profile_description in simulation_phases:
        current_time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        c_lat, c_lon = generate_mock_coordinate(HOME_LAT, HOME_LON, east_offset, north_offset)
        displacement_delta = calculate_distance(HOME_LAT, HOME_LON, c_lat, c_lon)
        is_breached = displacement_delta > GEOFENCE_RADIUS_M
        
        status_label = "BREACH_ACTIVE" if is_breached else "SECURED_OPERATIONAL"
        alert_label = "CRITICAL_THEFT_ALARM" if is_breached else "NONE"
        
        timestamps.append(current_time_str)
        latitudes.append(c_lat)
        longitudes.append(c_lon)
        speeds.append(current_speed)
        distances.append(displacement_delta)
        
        print(f"\n[{current_time_str}] Vector Class: {profile_description}")
        print(f" -> Mapping Index: {c_lat:.6f}, {c_lon:.6f} | Delta: {displacement_delta:.2f}m")
        if is_breached:
            print(" ❌ [ENGINE BLOCK] Remote Hardware Relays Disrupted Over-The-Air!")
            
        append_telemetry_to_csv(current_time_str, c_lat, c_lon, current_speed, status_label, alert_label)
        
        payload = {
            "api_key": WRITE_API_KEY, "field1": f"{c_lat:.6f}", "field2": f"{c_lon:.6f}", 
            "field3": f"{current_speed:.2f}", "field5": "1" if is_breached else "0"
        }
        try:
            requests.post(THINGSPEAK_WRITE_URL, data=payload, timeout=2)
        except Exception:
            pass
        time.sleep(1)
        
    print("\n=====================================================================")
    generate_analytics_dashboard(timestamps, latitudes, longitudes, speeds, distances)
    generate_pdf_report()

if __name__ == "__main__":
    run_simulation_pipeline()