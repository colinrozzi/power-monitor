#!/usr/bin/env python3
import subprocess
import re
import time
from datetime import datetime

def get_power_data():
    """Get current power draw from the charging cable"""
    try:
        # Query IOKit for power adapter information
        result = subprocess.run(
            ['ioreg', '-rw0', '-c', 'AppleSmartBattery', '-a'],
            capture_output=True,
            text=True
        )
        
        # Parse adapter voltage and current from AdapterDetails
        adapter_voltage = None
        adapter_current = None
        system_power_in = None
        
        # Look for AdapterVoltage
        match = re.search(r'"AdapterVoltage"\s*=\s*(\d+)', result.stdout)
        if match:
            adapter_voltage = int(match.group(1))
        
        # Find the Current within AdapterDetails section
        match = re.search(r'"AdapterDetails"[^}]+?"Current"\s*=\s*(\d+)', result.stdout, re.DOTALL)
        if match:
            adapter_current = int(match.group(1))
        
        # Get SystemPowerIn
        match = re.search(r'"SystemPowerIn"\s*=\s*(\d+)', result.stdout)
        if match:
            system_power_in = int(match.group(1))
        
        # Calculate wattage from adapter specs (voltage in mV, current in mA)
        adapter_wattage = None
        if adapter_voltage and adapter_current:
            adapter_wattage = round((adapter_voltage * adapter_current) / 1000000, 2)
        
        # System power is in mW
        system_wattage = None
        if system_power_in:
            system_wattage = round(system_power_in / 1000, 2)
        
        return {
            'timestamp': datetime.now().isoformat(),
            'adapter_voltage_mv': adapter_voltage,
            'adapter_current_ma': adapter_current,
            'adapter_wattage': adapter_wattage,
            'system_power_in_mw': system_power_in,
            'system_wattage': system_wattage
        }
    except Exception as e:
        print(f"Error reading power data: {e}")
        return None

def main():
    output_file = 'power_log.csv'
    interval = 5  # seconds between measurements
    
    # Create CSV header if file doesn't exist
    try:
        with open(output_file, 'x') as f:
            f.write('timestamp,adapter_voltage_mv,adapter_current_ma,adapter_wattage,system_power_in_mw,system_wattage\n')
    except FileExistsError:
        pass
    
    print(f"Monitoring power draw... (logging to {output_file})")
    print("Press Ctrl+C to stop\n")
    
    try:
        while True:
            data = get_power_data()
            if data and data['adapter_wattage']:
                # Write to CSV
                with open(output_file, 'a') as f:
                    f.write(f"{data['timestamp']},{data['adapter_voltage_mv']},{data['adapter_current_ma']},{data['adapter_wattage']},{data['system_power_in_mw']},{data['system_wattage']}\n")
                
                print(f"{data['timestamp']}: Adapter: {data['adapter_wattage']}W | System: {data['system_wattage']}W")
            else:
                print(f"{datetime.now().isoformat()}: No power data available")
            
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

if __name__ == '__main__':
    main()
