import random
import time

target_rpm = 1500
file = open("motor_log.csv" , "w")
file.write("Reading,Target_RPM,Actual_RPM,Error,Status\n")

for reading in range(1,6):
    actual_rpm = target_rpm - random.randint(0, 80)
    error = target_rpm - actual_rpm
    status = "WARNING" if error > 50 else "OK"

    print("Reading" , reading, " | RPM:", actual_rpm, " |Error:", error, "|", status)
    file.write(f"{reading},{target_rpm},{actual_rpm},{error},{status}\n")
    time.sleep(1)

    file.close()
    print("Done! Saved to motor_log.csv")
    