#!/usr/bin/env python3
from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import threading
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'wireless_security_key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Global variables for modules
WIFI_AVAILABLE = False
BLUETOOTH_AVAILABLE = False
wifi_tester = None
bt_tester = None
scan_data = {'wifi_networks': {}, 'bluetooth_devices': {}}

# Try to import modules
try:
    from modules.wifi_security import WiFiSecurityTester
    wifi_tester = WiFiSecurityTester()
    WIFI_AVAILABLE = True
except ImportError:
    WIFI_AVAILABLE = False

try:
    from modules.bluetooth_security import BluetoothSecurityTester
    bt_tester = BluetoothSecurityTester()
    BLUETOOTH_AVAILABLE = True
except ImportError:
    BLUETOOTH_AVAILABLE = False

@app.route('/')
def dashboard():
    return render_template('dashboard.html', 
                         wifi_available=WIFI_AVAILABLE, 
                         bluetooth_available=BLUETOOTH_AVAILABLE)

@app.route('/wifi')
def wifi_page():
    return render_template('wifi.html', wifi_available=WIFI_AVAILABLE)

@app.route('/bluetooth')
def bluetooth_page():
    return render_template('bluetooth.html', bluetooth_available=BLUETOOTH_AVAILABLE)

@app.route('/reports')
def reports_page():
    return render_template('reports.html')

@app.route('/tools')
def tools_page():
    return render_template('tools.html')

# WiFi Socket Events
@socketio.on('wifi_scan')
def handle_wifi_scan(data):
    if not WIFI_AVAILABLE or not wifi_tester:
        emit('wifi_results', {'error': 'WiFi module not available', 'networks': {}})
        return
    
    def run_scan():
        try:
            interface = data.get('interface', 'en0')
            duration = data.get('duration', 30)
            
            wifi_tester.set_interface(interface)
            wifi_tester.enable_monitor_mode()
            
            socketio.emit('scan_started', {'message': f'WiFi scan started on {interface}'})
            
            networks = wifi_tester.scan_networks(duration)
            scan_data['wifi_networks'] = networks
            
            socketio.emit('wifi_results', {'networks': networks})
            
        except Exception as e:
            socketio.emit('wifi_results', {'error': str(e), 'networks': {}})
    
    threading.Thread(target=run_scan).start()

@socketio.on('deauth_attack')
def handle_deauth_attack(data):
    if not WIFI_AVAILABLE or not wifi_tester:
        emit('attack_result', {'error': 'WiFi module not available'})
        return
    
    def run_attack():
        try:
            target_bssid = data.get('target_bssid')
            client_mac = data.get('client_mac')
            count = data.get('count', 10)
            
            socketio.emit('attack_started', {'message': f'Starting deauth attack on {target_bssid}'})
            wifi_tester.deauth_attack(target_bssid, client_mac, count)
            socketio.emit('attack_result', {'success': True, 'message': 'Deauth attack completed'})
            
        except Exception as e:
            socketio.emit('attack_result', {'error': str(e)})
    
    threading.Thread(target=run_attack).start()

# Bluetooth Socket Events
@socketio.on('bluetooth_scan')
def handle_bluetooth_scan(data):
    if not BLUETOOTH_AVAILABLE or not bt_tester:
        emit('bluetooth_results', {'error': 'Bluetooth module not available', 'devices': {}})
        return
    
    def run_scan():
        try:
            duration = data.get('duration', 10)
            socketio.emit('scan_started', {'message': f'Bluetooth scan started ({duration}s)'})
            
            devices = bt_tester.scan_classic_bluetooth(duration)
            scan_data['bluetooth_devices'] = devices
            
            socketio.emit('bluetooth_results', {'devices': devices})
            
        except Exception as e:
            socketio.emit('bluetooth_results', {'error': str(e), 'devices': {}})
    
    threading.Thread(target=run_scan).start()

def start_web_interface():
    print("[+] Starting wireless security web interface on port 5003...")
    socketio.run(app, debug=False, host='0.0.0.0', port=5003)
