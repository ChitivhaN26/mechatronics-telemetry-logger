# System Architecture

## Data Pipeline Overview
1. **Threshold Monitor (`motor_test.py`)**: Evaluates single-point motor RPM readings against a 1500 RPM target and triggers a voltage warning when error exceeds 50 RPM.
2. **Telemetry Logger (`motor_logger.py`)**: Simulates continuous conveyor motor operation and writes timestamped readings (`Reading`, `Target_RPM`, `Actual_RPM`, `Error`, `Status`) into `motor_log.csv`.
3. **Diagnostic Analyzer (`analyze_log.py`)**: Parses `motor_log.csv` to compute total sample count, average RPM error, and total fault warnings.

## Hardware & Control Mapping
- **Simulated Sensor**: Optical rotary encoder measuring shaft speed (RPM).
- **Fault Threshold**: `Error > 50 RPM` indicates mechanical load increase or under-voltage condition.
