#!/usr/bin/env python3
import argparse
import sys
import threading
import time

# Initialize module availability flags
WIFI_AVAILABLE = False
BLUETOOTH_AVAILABLE = False
WEB_AVAILABLE = False

# Try to import WiFi module
try:
    from modules.wifi_security import WiFiSecurityTester
    WIFI_AVAILABLE = True
    print("✅ WiFi module loaded successfully")
except ImportError as e:
    print(f"❌ WiFi module error: {e}")
    WIFI_AVAILABLE = False

# Try to import Bluetooth module
try:
    from modules.bluetooth_security import BluetoothSecurityTester
    BLUETOOTH_AVAILABLE = True
    print("✅ Bluetooth module loaded successfully")
except ImportError as e:
    print(f"❌ Bluetooth module error: {e}")
    BLUETOOTH_AVAILABLE = False

# Try to import Web interface
try:
    from web_interface.app import socketio, app
    WEB_AVAILABLE = True
    print("✅ Web interface loaded successfully")
except ImportError as e:
    print(f"❌ Web interface error: {e}")
    WEB_AVAILABLE = False

def main():
    parser = argparse.ArgumentParser(description="📡 Wireless Security Arsenal")
    parser.add_argument('--mode', choices=['wifi', 'bluetooth', 'web', 'all'], 
                       default='all', help='Operation mode')
    parser.add_argument('--interface', help='Wireless interface (auto-detect if not specified)')
    parser.add_argument('--target', help='Target MAC address')
    parser.add_argument('--duration', type=int, default=30, help='Scan duration')
    parser.add_argument('--host', default='127.0.0.1', help='Web server host')
    parser.add_argument('--port', type=int, default=5003, help='Web server port')
    
    args = parser.parse_args()
    
    print("📡 Wireless Security Arsenal")
    print("=" * 40)
    print(f"📡 WiFi Module: {'✅ Available' if WIFI_AVAILABLE else '❌ Not Available'}")
    print(f"📶 Bluetooth Module: {'✅ Available' if BLUETOOTH_AVAILABLE else '❌ Not Available'}")
    print(f"🌐 Web Interface: {'✅ Available' if WEB_AVAILABLE else '❌ Not Available'}")
    print("=" * 40)
    
    if args.mode == 'wifi' or args.mode == 'all':
        if WIFI_AVAILABLE:
            print("[+] WiFi Security Testing Mode")
            wifi_tester = WiFiSecurityTester()
            wifi_tester.set_interface(args.interface)
            
            if args.target:
                wifi_tester.enable_monitor_mode()
                wifi_tester.deauth_attack(args.target)
            else:
                wifi_tester.enable_monitor_mode()
                networks = wifi_tester.scan_networks(args.duration)
                print(f"[+] Found {len(networks)} networks")
        else:
            print("[-] WiFi module not available")
            
    if args.mode == 'bluetooth' or args.mode == 'all':
        if BLUETOOTH_AVAILABLE:
            print("[+] Bluetooth Security Testing Mode")
            bt_tester = BluetoothSecurityTester()
            
            devices = bt_tester.scan_classic_bluetooth(args.duration)
            print(f"[+] Found {len(devices)} Bluetooth devices")
        else:
            print("[-] Bluetooth module not available")
            
    if args.mode == 'web' or args.mode == 'all':
        if WEB_AVAILABLE:
            print(f"[+] Starting web interface on {args.host}:{args.port}")
            
            if args.mode == 'all':
                web_thread = threading.Thread(target=lambda: socketio.run(app, host=args.host, port=args.port, debug=False))
                web_thread.daemon = True
                web_thread.start()
                
                print(f"\n[+] Wireless Security Arsenal ready!")
                print(f"[+] Web interface: http://{args.host}:{args.port}")
                print("[+] Press Ctrl+C to stop")
                
                try:
                    while True:
                        time.sleep(1)
                except KeyboardInterrupt:
                    print("\n[!] Shutting down...")
                    sys.exit(0)
            else:
                socketio.run(app, host=args.host, port=args.port, debug=False)
        else:
            print("[-] Web interface not available")
            print("[!] Try installing missing dependencies:")
            print("    pip3 install flask flask-socketio")

if __name__ == "__main__":
    main()
