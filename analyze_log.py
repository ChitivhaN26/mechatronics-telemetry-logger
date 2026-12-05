file = open("motor_log.csv", "r")
lines = file.readliness()[1:]
file.close()

total_error = 0
warnings = or
for line in lines:
    parts = line.strip().split(",")
    error = int(parts[3])
    status = parts[4]

    average_error = total_error / len(lines)

    print("Total Readings:", len(lines))
    print("Average RPM Error:", round(average_error, 1))
    print("Total Warnings:", warnings)