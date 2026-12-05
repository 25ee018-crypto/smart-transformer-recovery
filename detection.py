
def detect_fault(voltage, current, temperature, load):
    faults = []

    if voltage < 210:
        faults.append("LOW VOLTAGE")

    if current > 100:
        faults.append("HIGH CURRENT")

    if temperature > 80:
        faults.append("HIGH TEMPERATURE")

    if load > 80:
        faults.append("OVERLOAD")

    if len(faults) == 0:
        return "NORMAL"

    return ", ".join(faults)
