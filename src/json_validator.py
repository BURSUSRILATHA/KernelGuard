import json

LOG_FILE = "logs/process_events.json"

REQUIRED_FIELDS = ["Timestamp", "Process Name", "PID"]


def validate_json_events():

    try:
        with open(LOG_FILE, "r") as file:
            events = json.load(file)

        if not isinstance(events, list):
            print("Invalid JSON structure: Expected a list of events.")
            return

        valid_records = 0
        invalid_records = 0

        for event in events:

            if isinstance(event, dict) and all(
                field in event for field in REQUIRED_FIELDS
            ):
                valid_records += 1
            else:
                invalid_records += 1

        print("\n========== JSON VALIDATION REPORT ==========")
        print(f"Total Records   : {len(events)}")
        print(f"Valid Records   : {valid_records}")
        print(f"Invalid Records : {invalid_records}")

        if invalid_records == 0:
            print("Validation Status: PASSED")
        else:
            print("Validation Status: FAILED")

        print("============================================")

    except FileNotFoundError:
        print("JSON event log file not found.")

    except json.JSONDecodeError:
        print("Invalid JSON format.")


if __name__ == "__main__":
    validate_json_events()
