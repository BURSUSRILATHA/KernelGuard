import json

LOG_FILE = "logs/process_events.json"


def search_json_events(search_name):

    found = False
    total_matches = 0

    try:
        with open(LOG_FILE, "r") as file:
            events = json.load(file)

        for event in events:

            process_name = event["Process Name"]

            if search_name.lower() in process_name.lower():

                if not found:
                    print("\n========== JSON SEARCH RESULTS ==========")

                found = True
                total_matches += 1

                print(f"Timestamp : {event['Timestamp']}")
                print(f"Process   : {process_name}")
                print(f"PID       : {event['PID']}")
                print("-" * 40)

        if found:
            print(f"\nTotal matching events: {total_matches}")
        else:
            print(f"\nNo records found for: {search_name}")

    except FileNotFoundError:
        print("JSON event log file not found.")

    except (json.JSONDecodeError, KeyError, TypeError):
        print("Invalid data found in the JSON log.")


if __name__ == "__main__":

    search_name = input("Enter process name to search: ").strip()

    if search_name:
        search_json_events(search_name)
    else:
        print("Please enter a process name.")
