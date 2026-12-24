import csv
import os
from collections import Counter

LOG_FILE = "logs/process_events.csv"
REPORT_FILE = "logs/process_activity_report.txt"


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

        report_lines = []

        report_lines.append("========== KERNELGUARD PROCESS ACTIVITY REPORT ==========")
        report_lines.append(f"Total Process Events : {total_events}")
        report_lines.append(f"Unique Processes     : {len(process_counts)}")
        report_lines.append("")
        report_lines.append("========== PROCESS-WISE EVENT COUNT ==========")

        for process, count in process_counts.most_common():
            report_lines.append(f"{process:<20} : {count}")

        if process_counts:
            most_common = process_counts.most_common(1)[0]

            report_lines.append("")
            report_lines.append("========== MOST FREQUENT PROCESS ==========")
            report_lines.append(f"Process : {most_common[0]}")
            report_lines.append(f"Events  : {most_common[1]}")

        report_lines.append("=========================================================")

        report_text = "\n".join(report_lines)

        print("\n" + report_text)

        os.makedirs("logs", exist_ok=True)

        with open(REPORT_FILE, "w") as file:
            file.write(report_text + "\n")

        print(f"\nReport saved successfully: {REPORT_FILE}")

    except FileNotFoundError:
        print("Process event log file not found.")


if __name__ == "__main__":
    generate_process_report()