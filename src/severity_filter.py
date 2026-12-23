import csv
from event_severity import classify_process_severity

LOG_FILE = "logs/process_events.csv"


def filter_events_by_severity(selected_severity):

    total_matches = 0

    try:
        with open(LOG_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            print("\n========== SEVERITY FILTER RESULTS ==========")

            for row in reader:

                process_name = row["Process Name"]
                severity = classify_process_severity(process_name)

                if severity == selected_severity:

                    total_matches += 1

                    print(f"Timestamp : {row['Timestamp']}")
                    print(f"Process   : {process_name}")
                    print(f"PID       : {row['PID']}")
                    print(f"Severity  : {severity}")
                    print("-" * 40)

            print(f"\nTotal matching events: {total_matches}")

            if total_matches == 0:
                print(f"No {selected_severity} events found.")

    except FileNotFoundError:
        print("Process event log file not found.")


if __name__ == "__main__":

    print("\n========== KERNELGUARD SEVERITY FILTER ==========")
    print("1. INFO Events")
    print("2. WARNING Events")

    choice = input("Enter your choice (1-2): ").strip()

    if choice == "1":
        filter_events_by_severity("INFO")

    elif choice == "2":
        filter_events_by_severity("WARNING")

    else:
        print("Invalid choice. Please enter 1 or 2.")
