
import json
from collections import Counter

LOG_FILE = "logs/process_events.json"


def display_json_statistics():
    try:
        with open(LOG_FILE, "r") as file:
            events = json.load(file)

        if not isinstance(events, list):
            print("Invalid JSON structure: Expected a list of events.")
            return

        process_names = [
            event["Process Name"]
            for event in events
            if isinstance(event, dict)
            and isinstance(event.get("Process Name"), str)
            and event["Process Name"].strip()
        ]

        process_counts = Counter(process_names)

        print("\n========== JSON EVENT STATISTICS ==========")
        print(f"Total Records         : {len(events)}")
        print(f"Records with Process  : {len(process_names)}")
        print(f"Unique Process Names  : {len(process_counts)}")

        print("\nProcess-wise Event Counts:")

        if process_counts:
            for process_name, count in sorted(
                process_counts.items(),
                key=lambda item: (-item[1], item[0].lower())
            ):
                print(f"{process_name:<20} : {count}")

            most_common_process, highest_count = process_counts.most_common(1)[0]
            print(f"\nMost Frequent Process : {most_common_process}")
            print(f"Event Count           : {highest_count}")
        else:
            print("\nNo valid process names found.")

        print("===========================================")

    except FileNotFoundError:
        print("JSON event log file not found.")

    except json.JSONDecodeError:
        print("Invalid JSON format.")


if __name__ == "__main__":
    display_json_statistics()
