# 📡 Wireless Security Arsenal

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-blue?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Scapy](https://img.shields.io/badge/Scapy-2.5.0-blue?style=flat&logo=python&logoColor=white)](https://scapy.net/)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS-blue)](https://github.com/Jybhavsar12/wireless-security-arsenal)

**🎯 Advanced Wireless Security Testing & Monitoring Platform**

*Comprehensive WiFi and Bluetooth security assessment toolkit*

[🚀 Quick Start](#-quick-start) • [📖 Documentation](#-documentation) • [🛠️ Features](#️-features) • [⚠️ Legal Notice](#️-legal-notice)

</div>

---

## 🔥 Overview

The **Wireless Security Arsenal** is a comprehensive wireless security testing platform designed for authorized penetration testing, security research, and network monitoring. Built with Python and featuring a cyberpunk-inspired web interface, this toolkit provides advanced WiFi and Bluetooth security assessment capabilities.

### 🎭 Key Highlights

- **📡 WiFi Security Testing** - Network discovery, vulnerability assessment, and monitoring
- **🔵 Bluetooth Security** - Classic Bluetooth and BLE device discovery and analysis
- **🌐 Real-Time Web Dashboard** - Monitor wireless networks and devices in real-time
- **📊 Advanced Analytics** - Signal strength analysis and network visualization
- **🎨 Cyberpunk Interface** - Matrix-inspired security dashboard
- **🔍 Cross-Platform Support** - Linux and macOS compatibility

---

## 🛠️ Features

### 📡 WiFi Security Testing

| Feature | Description | Status |
|---------|-------------|--------|
| **Network Discovery** | Scan for WiFi networks and access points | ✅ Active |
| **Client Detection** | Identify connected devices and clients | ✅ Active |
| **Signal Analysis** | Monitor signal strength and channel usage | ✅ Active |
| **Security Assessment** | Analyze encryption and security protocols | ✅ Active |
| **Monitor Mode** | Raw packet capture and analysis | ✅ Active |
| **Deauth Detection** | Detect deauthentication attacks | ✅ Active |

### 🔵 Bluetooth Security Testing

| Feature | Description | Status |
|---------|-------------|--------|
| **Device Discovery** | Scan for Bluetooth and BLE devices | ✅ Active |
| **Service Enumeration** | Identify available services and characteristics | ✅ Active |
| **RSSI Monitoring** | Signal strength analysis | ✅ Active |
| **Vulnerability Assessment** | Security protocol analysis | ✅ Active |
| **BLE Support** | Modern Bluetooth Low Energy testing | ✅ Active |
| **Cross-Platform** | Linux and macOS compatibility | ✅ Active |

### 🌐 Web Interface Features

- **🔄 Real-Time Updates** - Live network and device monitoring
- **📊 Interactive Charts** - Signal strength and network analytics
- **🎨 Cyberpunk Design** - Matrix-inspired UI with animations
- **📱 Responsive Layout** - Works on desktop, tablet, and mobile
- **🔍 Advanced Filtering** - Search and filter networks/devices
- **📈 Historical Data** - Track changes over time

---

## 🚀 Quick Start

### ⚡ One-Command Setup

```bash
# Clone the repository
git clone https://github.com/Jybhavsar12/wireless-security-arsenal.git
cd wireless-security-arsenal

# Install dependencies
chmod +x install_dependencies.sh && ./install_dependencies.sh
```

### 🎯 Launch Platform

```bash
# Start web interface
python3 main.py --mode web

# WiFi scanning only
python3 main.py --mode wifi

# Bluetooth scanning only
python3 main.py --mode bluetooth

# Command line interface
python3 main.py --mode cli
```

### 🌐 Access Dashboard

Open your browser to: **http://localhost:5000**

---

## 📋 Requirements

### 🖥️ System Requirements

- **Python 3.8+**
- **Linux** (recommended) or **macOS**
- **Root/Administrator privileges** (for monitor mode)

### 📦 Dependencies

#### Core Libraries
- `scapy` - Packet manipulation and analysis
- `flask` - Web interface framework
- `flask-socketio` - Real-time web updates
- `python-nmap` - Network scanning
- `bleak` - Bluetooth Low Energy support

#### Platform-Specific
- **Linux**: `pybluez`, `pywifi` (full functionality)
- **macOS**: BLE-only support (pybluez compatibility issues)

### 🔧 System Packages

#### Ubuntu/Debian
```bash
sudo apt update
sudo apt install -y python3-pip libpcap-dev bluetooth bluez bluez-tools
```

#### macOS
```bash
# Install Homebrew if not present
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install dependencies
brew install python3 libpcap
```

---

## 📁 Project Structure

```
wireless-security-arsenal/
├── 🚀 install_dependencies.sh # Automated dependency installation
├── 🎯 main.py                 # Main application controller
├── 📋 requirements.txt        # Python dependencies
├── 📖 README.md               # This comprehensive documentation
├── 
├── 📡 modules/                # Core Security Modules
│   ├── __init__.py
│   ├── wifi_security.py      # WiFi security testing engine
│   └── bluetooth_security.py # Bluetooth security testing engine
├── 
├── 🌐 web_interface/          # Web Dashboard
│   ├── __init__.py
│   ├── app.py                 # Flask web application
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css      # Cyberpunk dashboard styling
│   │   └── js/
│   │       └── dashboard.js   # Real-time dashboard functionality
│   └── templates/
│       └── dashboard.html     # Main security dashboard
├── 
├── 📊 data/                   # Scan Results & Analytics
├── 📝 logs/                   # Application Logs
└── ⚙️ config/                 # Configuration Files
```

---

## 🎯 Usage Guide

### 📡 WiFi Security Testing

```bash
# Start WiFi monitoring
python3 main.py --mode wifi

# Web interface with WiFi focus
python3 main.py --mode web --interface wlan0
```

#### WiFi Features
- **Network Discovery**: Scan for access points and hidden networks
- **Client Monitoring**: Track connected devices and their activity
- **Security Analysis**: Identify weak encryption and vulnerabilities
- **Signal Mapping**: Visualize network coverage and strength
- **Packet Analysis**: Deep packet inspection and protocol analysis

### 🔵 Bluetooth Security Testing

```bash
# Start Bluetooth scanning
python3 main.py --mode bluetooth

# BLE-specific scanning
python3 main.py --mode bluetooth --ble-only
```

#### Bluetooth Features
- **Device Discovery**: Find nearby Bluetooth and BLE devices
- **Service Enumeration**: Identify available services and characteristics
- **Security Assessment**: Analyze pairing and encryption methods
- **RSSI Tracking**: Monitor signal strength and proximity
- **Vulnerability Detection**: Identify common Bluetooth security issues

### 🌐 Web Dashboard

The cyberpunk-inspired web interface provides:

- **📊 Real-Time Monitoring** - Live updates every 5 seconds
- **🎯 Network Overview** - Comprehensive network topology
- **📈 Signal Analytics** - Interactive charts and graphs
- **🔍 Device Details** - Detailed information about discovered devices
- **⚠️ Security Alerts** - Real-time vulnerability notifications
- **📱 Mobile Support** - Responsive design for all devices

---

## 🔧 Configuration

### 🛠️ Network Interface Setup

```bash
# List available interfaces
iwconfig

# Set interface to monitor mode (Linux)
sudo airmon-ng start wlan0

# Manual monitor mode setup
sudo ip link set wlan0 down
sudo iw wlan0 set monitor control
sudo ip link set wlan0 up
```

### ⚙️ Application Configuration

Create `config/settings.json`:

```json
{
  "wifi": {
    "interface": "wlan0",
    "scan_interval": 10,
    "monitor_mode": true
  },
  "bluetooth": {
    "scan_duration": 10,
    "ble_enabled": true,
    "classic_enabled": true
  },
  "web": {
    "host": "0.0.0.0",
    "port": 5000,
    "debug": false
  }
}
```

---

## 🔍 Troubleshooting

### 🚨 Common Issues

| Issue | Solution |
|-------|----------|
| **Permission denied** | Run with sudo: `sudo python3 main.py` |
| **Interface not found** | Check interface name: `iwconfig` or `ip link show` |
| **Monitor mode failed** | Install aircrack-ng: `sudo apt install aircrack-ng` |
| **Bluetooth not working** | Check service: `sudo systemctl status bluetooth` |
| **pybluez compilation error** | Use BLE-only mode on macOS |
| **Port 5000 in use** | Change port: `python3 main.py --port 8080` |

### 🛠️ Debug Mode

```bash
# Enable verbose logging
python3 main.py --mode web --debug

# Test network interface
python3 -c "
from scapy.all import *
print('Available interfaces:', get_if_list())
"

# Test Bluetooth functionality
python3 -c "
from modules.bluetooth_security import BluetoothSecurityTester
tester = BluetoothSecurityTester()
print('Bluetooth initialized successfully')
"
```

### 🔧 Platform-Specific Notes

#### Linux
- Full functionality available
- Requires root privileges for monitor mode
- Install aircrack-ng suite for advanced features

#### macOS
- BLE-only Bluetooth support
- Limited monitor mode capabilities
- Some features may require additional permissions

---

## 🎯 Security Testing Scenarios

### 🏢 Corporate Network Assessment

```bash
# 1. Start comprehensive scanning
sudo python3 main.py --mode web

# 2. Access dashboard
# Navigate to: http://localhost:5000

# 3. Monitor for:
#    - Rogue access points
#    - Weak encryption protocols
#    - Unauthorized devices
#    - Signal interference
```

### 🔵 Bluetooth Security Audit

```bash
# 1. Start Bluetooth scanning
python3 main.py --mode bluetooth

# 2. Look for:
#    - Discoverable devices
#    - Weak pairing methods
#    - Vulnerable services
#    - BLE security issues
```

### 📡 Wireless Penetration Testing

```bash
# 1. Network reconnaissance
sudo python3 main.py --mode wifi --interface wlan0

# 2. Client identification
# Monitor connected devices and their behavior

# 3. Security assessment
# Analyze encryption methods and vulnerabilities

# 4. Report generation
# Document findings through web interface
```

---

## 🤝 Contributing

We welcome contributions from the wireless security community!

### 🎯 How to Contribute

1. **🍴 Fork** the repository
2. **🌿 Create** a feature branch (`git checkout -b feature/awesome-feature`)
3. **💻 Commit** your changes (`git commit -m 'Add awesome feature'`)
4. **🚀 Push** to the branch (`git push origin feature/awesome-feature`)
5. **📝 Open** a Pull Request

### 🛠️ Development Guidelines

- Follow PEP 8 Python style guidelines
- Add comprehensive error handling
- Include detailed docstrings and comments
- Test on multiple platforms (Linux/macOS)
- Update documentation accordingly

---

## 📚 Documentation

### 📖 Additional Resources

- **🎯 [WiFi Security Guide](docs/wifi-security.md)** - Advanced WiFi testing techniques
- **🔵 [Bluetooth Security Guide](docs/bluetooth-security.md)** - Bluetooth assessment methods
- **🌐 [Web Interface Guide](docs/web-interface.md)** - Dashboard user manual
- **🛡️ [Security Best Practices](docs/security.md)** - Ethical testing guidelines
- **🔧 [API Reference](docs/api.md)** - Web API documentation

### 🎓 Learning Resources

- **Wireless Security Fundamentals** - Understanding WiFi and Bluetooth protocols
- **Penetration Testing Methodology** - Structured security assessment approach
- **Scapy Programming** - Advanced packet manipulation techniques
- **Flask Development** - Building security web applications
- **Cyberpunk UI Design** - Creating immersive security interfaces

---

## 🔮 Roadmap

### 🚀 Upcoming Features

- [ ] **🔐 WPA3 Security Testing** - Next-generation WiFi security assessment
- [ ] **📱 Mobile App** - Android/iOS companion application
- [ ] **🤖 AI-Powered Analysis** - Machine learning threat detection
- [ ] **☁️ Cloud Integration** - Remote monitoring and reporting
- [ ] **📊 Advanced Reporting** - PDF/Excel report generation
- [ ] **🔄 Automated Testing** - Scheduled security assessments
- [ ] **🌐 Multi-Site Monitoring** - Distributed wireless monitoring
- [ ] **📡 SDR Integration** - Software-defined radio support
- [ ] **🎭 Stealth Mode** - Passive monitoring capabilities
- [ ] **🐳 Docker Support** - Containerized deployment

### 🎯 Long-term Vision

Transform this arsenal into the **ultimate wireless security platform** with:

- **🤖 AI-Driven Threat Detection** - Automated vulnerability identification
- **🌍 Global Threat Intelligence** - Real-time wireless threat feeds
- **🎭 Advanced Evasion** - Anti-detection capabilities
- **📊 Predictive Analytics** - Wireless security trend analysis
- **🛡️ Automated Response** - Self-defending wireless infrastructure

---

## ⚠️ Legal Notice

### 🚨 IMPORTANT DISCLAIMER

```
⚠️  WARNING: FOR AUTHORIZED TESTING ONLY!

This toolkit is designed exclusively for:
✅ Authorized wireless security assessments
✅ Educational and research purposes
✅ Testing your own networks and devices
✅ Compliance and security auditing

❌ DO NOT USE FOR:
❌ Unauthorized network access
❌ Illegal surveillance or monitoring
❌ Attacking networks you don't own
❌ Any malicious activities

🚨 LEGAL RESPONSIBILITY:
Users are solely responsible for ensuring compliance with all applicable laws and regulations. The authors assume no liability for misuse of this software.
```

### 📜 Ethical Guidelines

- **Always obtain proper authorization** before testing
- **Respect privacy and confidentiality** of discovered information
- **Follow responsible disclosure** for any vulnerabilities found
- **Comply with local laws and regulations** regarding wireless testing
- **Use for defensive purposes** to improve security posture

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Scapy Community** - For the powerful packet manipulation library
- **Flask Team** - For the excellent web framework
- **Wireless Security Researchers** - For advancing the field
- **Open Source Community** - For continuous inspiration and support
- **Cyberpunk Aesthetics** - For the visual inspiration

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/Jybhavsar12/wireless-security-arsenal/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Jybhavsar12/wireless-security-arsenal/discussions)
- **Email**: jyotbhavsar2003@gmail.com

---

<div align="center">

## 📡 Ready to Secure the Wireless World?

**Deploy the Wireless Security Arsenal and start your assessment in under 60 seconds!**

```bash
git clone https://github.com/Jybhavsar12/wireless-security-arsenal.git
cd wireless-security-arsenal && chmod +x install_dependencies.sh && ./install_dependencies.sh
python3 main.py --mode web
```

**🎯 Access Dashboard: http://localhost:5000**

---

**Made with ❤️ and ☕ for the Wireless Security Community**

*Securing wireless networks, one frequency at a time.*

</div>