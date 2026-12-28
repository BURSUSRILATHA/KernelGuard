import csv
from datetime import datetime

LOG_FILE = "logs/process_events.csv"


def sort_process_events(sort_by):

    events = []

    try:
        with open(LOG_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                events.append(row)

        if sort_by == "timestamp":
            events.sort(
                key=lambda x: datetime.strptime(
                    x["Timestamp"], "%Y-%m-%d %H:%M:%S"
                )
            )

        elif sort_by == "process":
            events.sort(
                key=lambda x: x["Process Name"].lower()
            )

        elif sort_by == "pid":
            events.sort(
                key=lambda x: int(x["PID"])
            )

        else:
            print("Invalid sorting option.")
            return

        print("\n========== SORTED PROCESS EVENTS ==========")

        for row in events:
            print(f"Timestamp : {row['Timestamp']}")
            print(f"Process   : {row['Process Name']}")
            print(f"PID       : {row['PID']}")
            print("-" * 40)

        print(f"\nTotal events sorted: {len(events)}")

    except FileNotFoundError:
        print("Process event log file not found.")

    except (ValueError, KeyError):
        print("Invalid data found in the CSV log.")


if __name__ == "__main__":

    print("\n========== KERNELGUARD EVENT SORTING ==========")
    print("1. Sort by Timestamp")
    print("2. Sort by Process Name")
    print("3. Sort by PID")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        sort_process_events("timestamp")

    elif choice == "2":
        sort_process_events("process")

    elif choice == "3":
        sort_process_events("pid")

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
