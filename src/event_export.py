import csv
import json
import os

LOG_FILE = "logs/process_events.csv"
OUTPUT_FILE = "logs/process_events.json"


def export_process_events():

    try:
        with open(LOG_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            events = list(reader)

        with open(OUTPUT_FILE, "w") as file:
            json.dump(events, file, indent=4)

        print("\n========== JSON EXPORT SUCCESSFUL ==========")
        print(f"Total events exported: {len(events)}")
        print(f"JSON file saved at: {OUTPUT_FILE}")

    except FileNotFoundError:
        print("Process event log file not found.")

    except (ValueError, KeyError):
        print("Invalid data found in the CSV log.")


if __name__ == "__main__":
    export_process_events()
