import csv

LOG_FILE = "logs/process_events.csv"


def search_process_events(search_name):

    found = False

    try:
        with open(LOG_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:

                if search_name.lower() in row["Process Name"].lower():

                    if not found:
                        print("\n========== SEARCH RESULTS ==========")

                    found = True

                    print(f"Timestamp : {row['Timestamp']}")
                    print(f"Process   : {row['Process Name']}")
                    print(f"PID       : {row['PID']}")
                    print("-" * 40)

        if not found:
            print(f"\nNo records found for: {search_name}")

    except FileNotFoundError:
        print("Process event log file not found.")


if __name__ == "__main__":

    search_name = input("Enter process name to search: ").strip()

    if search_name:
        search_process_events(search_name)
    else:
        print("Please enter a process name.")