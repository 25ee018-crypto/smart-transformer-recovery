
# Smart Transformer Simulator

transformer_1 = {
    "name": "Transformer 1",
    "load": 95,
    "capacity": 100
}

transformer_2 = {
    "name": "Transformer 2",
    "load": 40,
    "capacity": 100
}

print("SMART TRANSFORMER SIMULATOR")
print("---------------------------")

for transformer in [transformer_1, transformer_2]:
    load_percentage = (
        transformer["load"] / transformer["capacity"]
    ) * 100

    print("\n", transformer["name"])
    print("Load:", transformer["load"], "kVA")
    print("Capacity:", transformer["capacity"], "kVA")
    print("Load Percentage:", load_percentage, "%")

    if load_percentage >= 80:
        print("Status: OVERLOAD WARNING")
    else:
        print("Status: NORMAL")

