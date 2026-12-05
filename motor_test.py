motor_name = "Conveyor_Motor_01"
target_rpm = 1500
actual_rpm = 1420

rpm_error = target_rpm - actual_rpm

print("Motor :" , motor_name)
print("RPM Error :" , rpm_error)

if rpm_error > 50:
    print("WARNING: Motor running too slow! Increase voltage.")
else:
    print("STATUS: Motor speed OK.")