#!/bin/bash

echo "📡 Wireless Security Arsenal"
echo "============================"

# Install system dependencies
sudo apt update
sudo apt install -y aircrack-ng reaver pixiewps hostapd dnsmasq \
    bluetooth bluez bluez-tools rfkill wireshark-common \
    python3-pip git build-essential libpcap-dev

# Install Python dependencies
pip3 install scapy pybluez wifi pywifi bleak asyncio \
    flask flask-socketio python-nmap netaddr \
    matplotlib seaborn pandas numpy

# Create project structure
mkdir -p {modules,web_interface,logs,captures,wordlists,reports}
mkdir -p web_interface/{templates,static/{css,js}}

echo "[+] Wireless Security Arsenal deployed!"
echo ""
echo "Usage:"
echo "  python3 main.py --mode wifi     # WiFi security testing"
echo "  python3 main.py --mode bluetooth # Bluetooth security"
echo "  python3 main.py --mode web       # Web dashboard"
echo ""
echo "⚠️  WARNING: For authorized testing only!"