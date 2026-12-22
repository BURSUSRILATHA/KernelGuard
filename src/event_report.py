import csv
from collections import Counter

LOG_FILE = "logs/process_events.csv"


def generate_process_report():

    process_counts = Counter()
    total_events = 0

    try:
        with open(LOG_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                process_name = row["Process Name"]

                process_counts[process_name] += 1
                total_events += 1

        print("\n========== KERNELGUARD PROCESS ACTIVITY REPORT ==========")

        print(f"Total Process Events : {total_events}")
        print(f"Unique Processes     : {len(process_counts)}")

        print("\n========== PROCESS-WISE EVENT COUNT ==========")

        for process, count in process_counts.most_common():
            print(f"{process:<20} : {count}")

        if process_counts:
            most_common = process_counts.most_common(1)[0]

            print("\n========== MOST FREQUENT PROCESS ==========")
            print(f"Process : {most_common[0]}")
            print(f"Events  : {most_common[1]}")

        print("=========================================================")

    except FileNotFoundError:
        print("Process event log file not found.")


if __name__ == "__main__":
    generate_process_report()