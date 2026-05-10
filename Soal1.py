data = {1: 5, 2: 4, 3: 16, 4: 30, 5: 10}

print(f"{'key':<5} {'value':<7} {'item'}")

for key, value in data.items():
    print(f"{key:<5} {value:<7} {key}")