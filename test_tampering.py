import json

# Load logs
with open("logs.json", "r") as file:
    logs = json.load(file)

# Tamper with log (change description of first log)
if logs:
    logs[0]["description"] = "HACKED DATA"

# Save back
with open("logs.json", "w") as file:
    json.dump(logs, file, indent=4)

print("Tampering done successfully.")