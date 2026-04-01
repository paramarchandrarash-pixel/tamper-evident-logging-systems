import json
import hashlib
import os
from datetime import datetime

LOG_FILE = "logs.json"


def load_logs():
    """Load logs from JSON file."""
    if not os.path.exists(LOG_FILE):
        return []

    try:
        with open(LOG_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_logs(logs):
    """Save logs to JSON file."""
    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=4)


def calculate_hash(index, timestamp, event_type, description, previous_hash):
    """Generate SHA-256 hash for a log entry."""
    log_data = f"{index}{timestamp}{event_type}{description}{previous_hash}"
    return hashlib.sha256(log_data.encode()).hexdigest()


def add_log(event_type, description):
    """Add a new log entry linked to previous log."""
    logs = load_logs()

    index = len(logs) + 1
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    previous_hash = logs[-1]["current_hash"] if logs else "0"

    current_hash = calculate_hash(index, timestamp, event_type, description, previous_hash)

    new_log = {
        "index": index,
        "timestamp": timestamp,
        "event_type": event_type,
        "description": description,
        "previous_hash": previous_hash,
        "current_hash": current_hash
    }

    logs.append(new_log)
    save_logs(logs)

    print("\nLog added successfully.\n")


def view_logs():
    """Display all logs."""
    logs = load_logs()

    if not logs:
        print("\nNo logs found.\n")
        return

    print("\n--- All Logs ---")
    for log in logs:
        print(f"Index        : {log['index']}")
        print(f"Timestamp    : {log['timestamp']}")
        print(f"Event Type   : {log['event_type']}")
        print(f"Description  : {log['description']}")
        print(f"Previous Hash: {log['previous_hash']}")
        print(f"Current Hash : {log['current_hash']}")
        print("-" * 50)


def verify_logs():
    """Verify integrity of the complete log chain."""
    logs = load_logs()

    if not logs:
        print("\nNo logs available to verify.\n")
        return True

    for i in range(len(logs)):
        log = logs[i]

        expected_previous_hash = "0" if i == 0 else logs[i - 1]["current_hash"]

        recalculated_hash = calculate_hash(
            log["index"],
            log["timestamp"],
            log["event_type"],
            log["description"],
            log["previous_hash"]
        )

        if log["previous_hash"] != expected_previous_hash:
            print(f"\nTampering detected at log index {log['index']} (previous hash mismatch).\n")
            return False

        if log["current_hash"] != recalculated_hash:
            print(f"\nTampering detected at log index {log['index']} (current hash mismatch).\n")
            return False

    print("\nLog chain is valid. No tampering detected.\n")
    return True