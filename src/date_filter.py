import csv
from datetime import datetime

LOG_FILE = "logs/process_events.csv"


def filter_events_by_date(start_date, end_date):

    try:
        start = datetime.strptime(start_date, "%Y-%m-%d").date()
        end = datetime.strptime(end_date, "%Y-%m-%d").date()

    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return

    if start > end:
        print("Start date cannot be after end date.")
        return

    total_matches = 0

    try:
        with open(LOG_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            print("\n========== DATE FILTER RESULTS ==========")

            for row in reader:
                event_time = datetime.strptime(
                    row["Timestamp"], "%Y-%m-%d %H:%M:%S"
                )

                event_date = event_time.date()

                if start <= event_date <= end:
                    total_matches += 1

                    print(f"Timestamp : {row['Timestamp']}")
                    print(f"Process   : {row['Process Name']}")
                    print(f"PID       : {row['PID']}")
                    print("-" * 40)

            print(f"\nTotal matching events: {total_matches}")

    except FileNotFoundError:
        print("Process event log file not found.")

    except ValueError:
        print("Invalid timestamp found in the CSV log.")


if __name__ == "__main__":

    print("\n========== KERNELGUARD DATE FILTER ==========")

    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()

    filter_events_by_date(start_date, end_date)
