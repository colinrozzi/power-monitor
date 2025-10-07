# Power Monitor

A lightweight Python script for keeping an eye on your Mac's charger and system power draw. It polls IOKit for adapter details and records them for later analysis.

## Features
- Logs adapter voltage, current, and calculated wattage
- Captures the system's reported power consumption alongside adapter data
- Appends timestamped readings to a CSV for trend analysis

## Requirements
- macOS with access to the `ioreg` command (available by default)
- Python 3.8 or newer

## Usage
1. (Optional) Create and activate a virtual environment.
2. Run the monitor:
   ```bash
   python power-monitor.py
   ```
3. The script records a data point every 5 seconds until you press `Ctrl+C`.

Each reading is appended to `power_log.csv` in the project root. The file is ignored by Git so you can collect local measurements without committing them.

## Data Columns
- `timestamp`
- `adapter_voltage_mv`
- `adapter_current_ma`
- `adapter_wattage`
- `system_power_in_mw`
- `system_wattage`

## Notes
- The script relies on fields exposed by `AppleSmartBattery`, so it is intended for Macs with USB-C or MagSafe power adapters.
- If you see "No power data available", the system did not expose adapter details at that moment—usually because the machine is on battery or still negotiating.

## Next Steps
- Adjust the polling interval by editing the `interval` value in `main()`.
- Import the CSV into your tool of choice (Numbers, Excel, pandas) for plotting or deeper analysis.
