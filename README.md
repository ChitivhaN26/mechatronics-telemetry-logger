# Mechatronics Telemetry Logger

A Python-based motor speed monitoring, data logging, and fault analysis toolkit built to simulate industrial conveyor telemetry and automated diagnostics.

## Project Files

* **`motor_test.py`**: Checks real-time motor RPM against a target threshold and triggers a voltage warning if error exceeds 50 RPM.
* **`motor_logger.py`**: Simulates continuous motor sensor readings and logs timestamped telemetry data into `motor_log.csv`.
* **`motor_log.csv`**: Sample telemetry dataset containing target RPM, actual RPM, calculated error, and system status.
* **`analyze_log.py`**: Parses `motor_log.csv` to compute total readings, average RPM error, and total warning events.

## How to Run

1. **Generate telemetry data:**
   ```bash
   python3 motor_logger.py
   ```
2. **Analyze logged telemetry:**
   ```bash
   python3 analyze_log.py
   ```

## Sample Output

```text
Total Readings: 5
Average RPM Error: 46.6
Total Warnings: 3
```
