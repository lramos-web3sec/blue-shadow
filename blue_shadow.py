import asyncio
from bleak import BleakScanner
from datetime import datetime

# Formatting colors for the terminal output
BLUE = "\033[94m"
WHITE = "\033[97m"
RESET = "\033[0m"
BOLD = "\033[1m"

def detection_callback(device, advertising_data):
    """
    Callback function that triggers every time a BLE advertisement is captured.
    """
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    # Extract RSSI and device name if available
    rssi = advertising_data.rssi
    name = device.name if device.name else "Unknown Device"
    mac = device.address
    
    # Extract manufacturer data if present
    manuf_data = advertising_data.manufacturer_data
    manuf_str = f"Data: {list(manuf_data.values())}" if manuf_data else "No Gen Data"

    # Clean, scannable stealth log output
    print(f"[{timestamp}] {BLUE}{BOLD}[BLE_FOUND]{RESET} MAC: {WHITE}{mac}{RESET} | RSSI: {BLUE}{rssi}dBm{RESET} | Name: {WHITE}{name}{RESET} | {manuf_str}")

async def main():
    print(f"{BLUE}{BOLD}===================================================={RESET}")
    print(f"{BLUE}{BOLD}         BLUESHADOW: PASSIVE BLE STEALTH SNIFFER    {RESET}")
    print(f"{BLUE}{BOLD}===================================================={RESET}")
    print("[*] Initializing passive wireless reconnaissance...")
    print("[*] Scanning for proximity beacons and broadcast traffic... Press Ctrl+C to stop.\n")

    # Initialize the scanner with the detection callback trigger
    scanner = BleakScanner(detection_callback)
    
    try:
        # Start passive scanning loop
        await scanner.start()
        while True:
            await asyncio.sleep(1)
    except asyncio.CancelledError:
        pass
    finally:
        await scanner.stop()
        print(f"\n[*] Scanning stopped. BlueShadow standing down.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n[!] Session interrupted by user.")

