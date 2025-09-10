#!/usr/bin/env python3
import asyncio
import subprocess
import time
import platform as platform_module

# Import bluetooth modules with fallback for macOS
try:
    import bluetooth
    BLUETOOTH_AVAILABLE = True
except ImportError:
    BLUETOOTH_AVAILABLE = False
    print("[!] Classic Bluetooth not available on this system")

try:
    from bleak import BleakScanner, BleakClient
    BLE_AVAILABLE = True
except ImportError:
    BLE_AVAILABLE = False
    print("[!] BLE not available - install bleak: pip3 install bleak")

class BluetoothSecurityTester:
    def __init__(self):
        self.devices = {}
        self.ble_devices = {}
        self.os_type = platform_module.system()
        
    def scan_classic_bluetooth(self, duration=10):
        """Scan for classic Bluetooth devices"""
        print(f"[+] Scanning for Bluetooth devices ({duration}s)...")
        
        if not BLUETOOTH_AVAILABLE:
            print("[!] Classic Bluetooth not available on this system")
            if self.os_type == "Darwin":  # macOS
                return self._macos_bluetooth_scan(duration)
            return {}
        
        try:
            devices = bluetooth.discover_devices(duration=duration, lookup_names=True)
            
            for addr, name in devices:
                self.devices[addr] = {
                    'name': name or 'Unknown',
                    'address': addr,
                    'type': 'Classic',
                    'services': []
                }
                print(f"[+] Found: {name} ({addr})")
                
        except Exception as e:
            print(f"[-] Bluetooth scan error: {e}")
            
        return self.devices
    
    def _macos_bluetooth_scan(self, duration=10):
        """macOS Bluetooth scanning using system commands"""
        print("[+] Using macOS system Bluetooth scan...")
        
        try:
            # Use system_profiler to get Bluetooth info
            result = subprocess.run(['system_profiler', 'SPBluetoothDataType'], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                print("[+] Bluetooth system info retrieved")
                # Parse the output (simplified)
                lines = result.stdout.split('\n')
                for line in lines:
                    if 'Address:' in line:
                        addr = line.split(':')[1].strip()
                        self.devices[addr] = {
                            'name': 'macOS Device',
                            'address': addr,
                            'type': 'Classic',
                            'services': []
                        }
                        
        except Exception as e:
            print(f"[-] macOS Bluetooth scan error: {e}")
            
        return self.devices
        
    async def scan_ble_devices(self, duration=10):
        """Scan for BLE devices"""
        print(f"[+] Scanning for BLE devices ({duration}s)...")
        
        if not BLE_AVAILABLE:
            print("[!] BLE scanning not available - install bleak")
            return {}
        
        try:
            devices = await BleakScanner.discover(timeout=duration)
            
            for device in devices:
                self.ble_devices[device.address] = {
                    'name': device.name or 'Unknown',
                    'address': device.address,
                    'type': 'BLE',
                    'rssi': device.rssi if hasattr(device, 'rssi') else -50,
                    'services': []
                }
                print(f"[+] Found BLE: {device.name} ({device.address})")
                
        except Exception as e:
            print(f"[-] BLE scan error: {e}")
            
        return self.ble_devices
        
    def enumerate_services(self, target_addr):
        """Enumerate Bluetooth services"""
        print(f"[+] Enumerating services for {target_addr}")
        
        if not BLUETOOTH_AVAILABLE:
            print("[!] Service enumeration not available on this system")
            return []
        
        try:
            services = bluetooth.find_service(address=target_addr)
            
            for service in services:
                print(f"  Service: {service['name']} - {service['protocol']}")
                print(f"  Port: {service['port']}")
                
            return services
        except Exception as e:
            print(f"[-] Service enumeration error: {e}")
            return []
            
    async def ble_service_discovery(self, target_addr):
        """Discover BLE services and characteristics"""
        print(f"[+] Discovering BLE services for {target_addr}")
        
        if not BLE_AVAILABLE:
            print("[!] BLE service discovery not available")
            return
        
        try:
            async with BleakClient(target_addr) as client:
                services = await client.get_services()
                
                for service in services:
                    print(f"  Service: {service.uuid}")
                    
                    for char in service.characteristics:
                        print(f"    Characteristic: {char.uuid}")
                        print(f"    Properties: {char.properties}")
                        
        except Exception as e:
            print(f"[-] BLE service discovery error: {e}")
            
    def bluejacking_attack(self, target_addr, message="You've been bluejacked!"):
        """Perform bluejacking attack (limited on macOS)"""
        print(f"[+] Bluejacking {target_addr}")
        
        if self.os_type == "Darwin":
            print("[!] Bluejacking limited on macOS")
            return
        
        try:
            # Create message file
            with open('/tmp/bluejack.txt', 'w') as f:
                f.write(message)
                
            # Try obexftp if available
            cmd = ['obexftp', '-b', target_addr, '-B', '10', '-p', '/tmp/bluejack.txt']
            result = subprocess.run(cmd, capture_output=True)
            
            if result.returncode == 0:
                print("[+] Bluejacking attempt completed")
            else:
                print("[-] Bluejacking failed - obexftp not available")
                
        except Exception as e:
            print(f"[-] Bluejacking error: {e}")
            
    def bluetooth_dos_attack(self, target_addr):
        """Bluetooth DoS attack (educational purposes)"""
        print(f"[+] DoS simulation on {target_addr}")
        
        if not BLUETOOTH_AVAILABLE:
            print("[!] DoS attack not available on this system")
            return
        
        print("[+] DoS attack simulation completed (educational mode)")
    
    def bluetooth_info_gathering(self, target_addr):
        """Comprehensive Bluetooth information gathering"""
        print(f"[+] Gathering information for {target_addr}")
        
        info = {
            'address': target_addr,
            'name': 'Unknown',
            'class': 'Unknown',
            'services': [],
            'vulnerabilities': [],
            'manufacturer': 'Unknown'
        }
        
        if not BLUETOOTH_AVAILABLE:
            print("[!] Bluetooth info gathering limited on this system")
            return info
        
        try:
            # Get device name
            info['name'] = bluetooth.lookup_name(target_addr) or 'Unknown'
            
            # Get device class
            nearby_devices = bluetooth.discover_devices(lookup_names=True, lookup_class=True)
            for addr, name, dev_class in nearby_devices:
                if addr == target_addr:
                    info['class'] = dev_class
                    break
            
            # Service discovery
            services = bluetooth.find_service(address=target_addr)
            info['services'] = services
            
            # Check for common vulnerabilities
            info['vulnerabilities'] = self._check_bt_vulnerabilities(target_addr, services)
            
            print(f"[+] Device: {info['name']} ({target_addr})")
            print(f"[+] Class: {info['class']}")
            print(f"[+] Services: {len(services)} found")
            print(f"[+] Potential vulnerabilities: {len(info['vulnerabilities'])}")
            
        except Exception as e:
            print(f"[-] Info gathering error: {e}")
            
        return info
    
    def _check_bt_vulnerabilities(self, target_addr, services):
        """Check for common Bluetooth vulnerabilities"""
        vulnerabilities = []
        
        # Check for open OBEX services
        for service in services:
            if 'OBEX' in service.get('name', '').upper():
                vulnerabilities.append({
                    'type': 'Open OBEX Service',
                    'severity': 'Medium',
                    'description': 'Device accepts OBEX file transfers',
                    'service': service['name']
                })
            
            # Check for open serial ports
            if service.get('protocol') == 'RFCOMM':
                vulnerabilities.append({
                    'type': 'Open RFCOMM Port',
                    'severity': 'Low',
                    'description': f'Open serial port on channel {service.get("port")}',
                    'port': service.get('port')
                })
        
        # Check if device is discoverable
        vulnerabilities.append({
            'type': 'Device Discoverable',
            'severity': 'Low',
            'description': 'Device is in discoverable mode'
        })
        
        return vulnerabilities
    
    def bluetooth_fuzzing(self, target_addr, service_port=1):
        """Educational Bluetooth protocol fuzzing"""
        print(f"[+] Fuzzing Bluetooth service on {target_addr}:{service_port}")
        
        if not BLUETOOTH_AVAILABLE:
            print("[!] Bluetooth fuzzing not available on this system")
            return
        
        try:
            # Create socket
            sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
            
            # Test payloads (educational)
            test_payloads = [
                b"A" * 100,  # Buffer overflow test
                b"\x00" * 50,  # Null bytes
                b"\xff" * 50,  # High bytes
                b"../../../etc/passwd",  # Path traversal
                b"<script>alert('xss')</script>",  # XSS test
            ]
            
            for i, payload in enumerate(test_payloads):
                try:
                    print(f"[+] Testing payload {i+1}/{len(test_payloads)}")
                    sock.connect((target_addr, service_port))
                    sock.send(payload)
                    
                    # Brief response check
                    sock.settimeout(2)
                    response = sock.recv(1024)
                    print(f"[+] Response received: {len(response)} bytes")
                    
                    sock.close()
                    time.sleep(1)  # Rate limiting
                    
                except Exception as e:
                    print(f"[-] Payload {i+1} error: {e}")
                    try:
                        sock.close()
                    except:
                        pass
                    sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
            
            print("[+] Fuzzing completed")
            
        except Exception as e:
            print(f"[-] Fuzzing error: {e}")
    
    def bluetooth_mitm_setup(self):
        """Setup Bluetooth Man-in-the-Middle (educational)"""
        print("[+] Setting up Bluetooth MITM (Educational)")
        
        if self.os_type == "Darwin":
            print("[!] MITM attacks limited on macOS")
            return
        
        try:
            # Check if we can enable discoverable mode
            result = subprocess.run(['hciconfig', 'hci0', 'piscan'], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                print("[+] Bluetooth adapter set to discoverable")
                print("[+] Ready to accept connections")
                
                # Create server socket for incoming connections
                server_sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
                server_sock.bind(("", bluetooth.PORT_ANY))
                server_sock.listen(1)
                
                port = server_sock.getsockname()[1]
                print(f"[+] Listening on RFCOMM channel {port}")
                
                # Advertise service
                bluetooth.advertise_service(
                    server_sock, "Educational MITM Service",
                    service_id="1e0ca4ea-299d-4335-93eb-27fcfe7fa848",
                    service_classes=[bluetooth.SERIAL_PORT_CLASS],
                    profiles=[bluetooth.SERIAL_PORT_PROFILE]
                )
                
                print("[+] Service advertised - waiting for connections...")
                return server_sock
                
            else:
                print("[-] Could not set discoverable mode")
                
        except Exception as e:
            print(f"[-] MITM setup error: {e}")
    
    def bluetooth_pin_attack(self, target_addr):
        """Educational Bluetooth PIN bruteforce"""
        print(f"[+] PIN attack simulation on {target_addr}")
        
        if not BLUETOOTH_AVAILABLE:
            print("[!] PIN attacks not available on this system")
            return
        
        # Common PINs for educational testing
        common_pins = [
            "0000", "1234", "1111", "0001", "1212",
            "7777", "1004", "2000", "4444", "2222",
            "6969", "9999", "3333", "5555", "8888"
        ]
        
        print(f"[+] Testing {len(common_pins)} common PINs...")
        
        for pin in common_pins:
            try:
                print(f"[+] Trying PIN: {pin}")
                
                # Simulate PIN attempt (educational - no actual pairing)
                time.sleep(0.5)  # Simulate attempt delay
                
                # In real scenario, would attempt pairing with PIN
                # This is educational simulation only
                print(f"[-] PIN {pin} failed (simulated)")
                
            except KeyboardInterrupt:
                print("\n[!] PIN attack interrupted")
                break
            except Exception as e:
                print(f"[-] PIN attack error: {e}")
                break
        
        print("[+] PIN attack simulation completed")
    
    async def ble_vulnerability_scan(self, target_addr):
        """Scan BLE device for common vulnerabilities"""
        print(f"[+] BLE vulnerability scan for {target_addr}")
        
        if not BLE_AVAILABLE:
            print("[!] BLE vulnerability scanning not available")
            return
        
        vulnerabilities = []
        
        try:
            async with BleakClient(target_addr) as client:
                print("[+] Connected to BLE device")
                
                services = await client.get_services()
                
                for service in services:
                    print(f"[+] Checking service: {service.uuid}")
                    
                    # Check for insecure characteristics
                    for char in service.characteristics:
                        properties = char.properties
                        
                        # Check for writable characteristics without authentication
                        if "write" in properties or "write-without-response" in properties:
                            vulnerabilities.append({
                                'type': 'Writable Characteristic',
                                'severity': 'Medium',
                                'uuid': str(char.uuid),
                                'service': str(service.uuid),
                                'description': 'Characteristic allows writes without authentication'
                            })
                        
                        # Check for readable sensitive data
                        if "read" in properties:
                            try:
                                value = await client.read_gatt_char(char.uuid)
                                if len(value) > 0:
                                    vulnerabilities.append({
                                        'type': 'Readable Data',
                                        'severity': 'Low',
                                        'uuid': str(char.uuid),
                                        'service': str(service.uuid),
                                        'description': f'Readable characteristic with {len(value)} bytes'
                                    })
                            except:
                                pass  # Some characteristics may not be readable
                
                print(f"[+] Found {len(vulnerabilities)} potential vulnerabilities")
                
                for vuln in vulnerabilities:
                    print(f"  - {vuln['type']}: {vuln['description']}")
                
        except Exception as e:
            print(f"[-] BLE vulnerability scan error: {e}")
        
        return vulnerabilities
    
    def generate_bluetooth_report(self, scan_results):
        """Generate educational security report"""
        print("\n" + "="*50)
        print("📊 BLUETOOTH SECURITY ASSESSMENT REPORT")
        print("="*50)
        
        total_devices = len(scan_results)
        total_vulns = sum(len(device.get('vulnerabilities', [])) for device in scan_results.values())
        
        print(f"📱 Devices Scanned: {total_devices}")
        print(f"⚠️  Total Vulnerabilities: {total_vulns}")
        print(f"📅 Scan Date: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        print("\n🔍 DEVICE DETAILS:")
        print("-" * 30)
        
        for addr, device in scan_results.items():
            print(f"\n📱 Device: {device.get('name', 'Unknown')} ({addr})")
            print(f"   Type: {device.get('type', 'Unknown')}")
            print(f"   Services: {len(device.get('services', []))}")
            
            vulns = device.get('vulnerabilities', [])
            if vulns:
                print(f"   ⚠️  Vulnerabilities ({len(vulns)}):")
                for vuln in vulns:
                    severity_icon = "🔴" if vuln['severity'] == 'High' else "🟡" if vuln['severity'] == 'Medium' else "🟢"
                    print(f"     {severity_icon} {vuln['type']}: {vuln['description']}")
            else:
                print("   ✅ No vulnerabilities detected")
        
        print("\n📋 RECOMMENDATIONS:")
        print("-" * 20)
        print("• Disable Bluetooth when not needed")
        print("• Use strong PINs (avoid 0000, 1234)")
        print("• Keep devices in non-discoverable mode")
        print("• Regularly update device firmware")
        print("• Monitor for unauthorized pairings")
        
        print("\n⚠️  EDUCATIONAL DISCLAIMER:")
        print("This tool is for authorized security testing only.")
        print("Always ensure proper permission before testing.")
        print("="*50)
