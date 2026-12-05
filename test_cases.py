

from detection import detect_fault

test_cases = [
    {
        "name": "Normal Condition",
        "voltage": 230,
        "current": 80,
        "temperature": 40,
        "load": 50,
        "expected": "NORMAL"
    },
    {
        "name": "Low Voltage",
        "voltage": 190,
        "current": 80,
        "temperature": 40,
        "load": 50,
        "expected": "LOW VOLTAGE"
    },
    {
        "name": "High Temperature",
        "voltage": 230,
        "current": 80,
        "temperature": 90,
        "load": 50,
        "expected": "HIGH TEMPERATURE"
    },
    {
        "name": "Overload",
        "voltage": 230,
        "current": 80,
        "temperature": 40,
        "load": 95,
        "expected": "OVERLOAD"
    },
    {
        "name": "Multiple Faults",
        "voltage": 190,
        "current": 120,
        "temperature": 90,
        "load": 95,
        "expected": "LOW VOLTAGE, HIGH CURRENT, HIGH TEMPERATURE, OVERLOAD"
    },
    {
        "name": "High Current",
        "voltage": 230,
        "current": 120,
        "temperature": 40,
        "load": 50,
        "expected": "HIGH CURRENT"
    }
]

passed = 0

for test in test_cases:
    result = detect_fault(
        test["voltage"],
        test["current"],
        test["temperature"],
        test["load"]
    )

    success = result == test["expected"]

    if success:
        passed += 1

    print(test["name"], ":", "PASS" if success else "FAIL")
    print("Expected:", test["expected"])
    print("Actual:", result)
    print("--------------------")

print(f"Test Result: {passed}/{len(test_cases)} passed")
