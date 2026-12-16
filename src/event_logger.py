
import csv
import os
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "process_events.csv")


def log_process_event(process_name, process_id):
    os.makedirs(LOG_DIR, exist_ok=True)

    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Timestamp", "Process Name", "PID"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            process_name,
            process_id
        ])
