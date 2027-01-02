import json

LOG_FILE = "logs/process_events.json"


def filter_json_events():

    process_name = input("Enter process name to search: ").strip()

    if not process_name:
        print("Please enter a valid process name.")
        return

    try:
        with open(LOG_FILE, "r") as file:
            events = json.load(file)

        if not isinstance(events, list):
            print("Invalid JSON structure: Expected a list of events.")
            return

        matching_events = [
            event for event in events
            if isinstance(event, dict)
            and isinstance(event.get("Process Name"), str)
            and process_name.lower() in event["Process Name"].lower()
        ]

        print("\n========== JSON EVENT FILTER ==========")

        if matching_events:
            for event in matching_events:
                print(f"Timestamp : {event.get('Timestamp', 'N/A')}")
                print(f"Process   : {event['Process Name']}")
                print(f"PID       : {event.get('PID', 'N/A')}")
                print("--------------------------------------")

            print(f"Total Matching Events: {len(matching_events)}")
        else:
            print("No matching process events found.")

        print("======================================")

    except FileNotFoundError:
        print("JSON event log file not found.")

    except json.JSONDecodeError:
        print("Invalid JSON format.")


if __name__ == "__main__":
    filter_json_events()