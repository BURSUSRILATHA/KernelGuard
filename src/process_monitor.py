
import subprocess
import re
from datetime import datetime
from event_logger import log_process_event
from event_filter import filter_process_event


def monitor_processes():
    print("=" * 55)
    print("             KERNELGUARD PROCESS MONITOR")
    print("=" * 55)

    filter_name = input(
        "Enter process name to filter (or press Enter for all): "
    ).strip()

    if filter_name == "":
        filter_name = None

    print(f"\n{'TIME':<12}{'PROCESS':<22}{'PID':<10}")
    print("-" * 55)
    print("Monitoring process execution events...")
    print("Press Ctrl+C to stop.\n")

    command = ["sudo", "cat", "/sys/kernel/tracing/trace_pipe"]

    try:
        with subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        ) as process:

            for line in process.stdout:
                match = re.search(
                    r"KernelGuard:\s+PID=(\d+)\s+COMM=(\S+)",
                    line
                )

                if match:
                    process_id = match.group(1)
                    process_name = match.group(2)

                    if not filter_process_event(process_name, filter_name):
                        continue

                    log_process_event(process_name, process_id)

                    current_time = datetime.now().strftime("%H:%M:%S")

                    print(
                        f"{current_time:<12}"
                        f"{process_name:<22}"
                        f"{process_id:<10}",
                        flush=True
                    )

    except KeyboardInterrupt:
        print("\nKernelGuard monitoring stopped.")


if __name__ == "__main__":
    monitor_processes()

