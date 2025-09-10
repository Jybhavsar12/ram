#!/bin/bash

echo "📡 Installing Wireless Security Arsenal Dependencies"
echo "=================================================="

# Detect OS
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "[+] Detected macOS"
    
    # Install Homebrew if not present
    if ! command -v brew &> /dev/null; then
        echo "[+] Installing Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    fi
    
    # Install system dependencies
    echo "[+] Installing system dependencies..."
    brew install python3 libpcap
    
    # Install Python dependencies (skip pybluez on macOS)
    echo "[+] Installing Python dependencies..."
    pip3 install scapy flask flask-socketio python-nmap netaddr matplotlib seaborn pandas numpy bleak
    
    echo "[!] Note: Classic Bluetooth features limited on macOS (using BLE only)"
    echo "[!] pybluez skipped due to macOS compatibility issues"
    
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "[+] Detected Linux"
    
    # Install system dependencies
    sudo apt update
    sudo apt install -y python3-pip libpcap-dev bluetooth bluez bluez-tools
    
    # Install Python dependencies
    pip3 install -r requirements.txt
    
else
    echo "[!] Unsupported OS: $OSTYPE"
    exit 1
fi

echo "[+] Dependencies installed successfully!"
