## Development Progress

### Day 1 – 14 December 2026
- Set up the Ubuntu WSL2 development environment.
- Installed the required eBPF development tools.
- Created the initial eBPF process monitoring program.
- Used the `sched_process_exec` tracepoint to detect process execution events.
- Compiled and attached the eBPF program.
- Developed a Python script to read kernel events from `trace_pipe`.
- Tested the initial process monitoring functionality.

### Day 2 – 15 December 2026
- Enhanced the eBPF program to capture process IDs (PID).
- Used `bpf_get_current_comm()` to capture process names.
- Used `bpf_get_current_pid_tgid()` to retrieve process IDs.
- Updated the Python monitoring script to extract PID and process name from kernel events.
- Displayed process names, PIDs, and timestamps in the terminal.
- Successfully compiled, attached, and tested the updated eBPF program.
- Pushed the Day 2 changes to GitHub.

### Day 3 – 16 December 2026: CSV Event Logging

- Created a Python event logger module (`event_logger.py`).
- Implemented CSV-based process event logging.
- Recorded timestamps, process names, and process IDs.
- Integrated CSV logging with the process monitoring script.
- Updated `.gitignore` to exclude generated CSV log files.
- Tested event logging with real process execution events.

### Day 4 – 17 December 2026: Process Name Filtering

- Created a separate event filtering module (`event_filter.py`).
- Implemented process-name-based event filtering.
- Added case-insensitive process name matching.
- Allowed users to monitor a specific process or all processes.
- Integrated filtering into the Python process monitor.
- Tested filtering and verified CSV logging.

### Day 5 – 18 December 2026: Event Severity Classification

- Created an event severity module (`event_severity.py`).
- Implemented rule-based process severity classification.
- Added INFO and WARNING severity levels.
- Created a simple watchlist containing selected process names.
- Integrated severity classification into the process monitor.
- Tested the classification functionality with different process names.

### Day 6 – 20 December 2026: Event Statistics and Monitoring Summary

- Created an event statistics module (`event_stats.py`).
- Implemented total process event counting.
- Added separate INFO and WARNING event counters.
- Integrated statistics tracking into the process monitor.
- Implemented an automatic monitoring summary displayed when monitoring stops.
- Tested the statistics feature using live eBPF process events.
- Verified the monitoring summary with 35 total events.
- ### Day 7 – 21 December 2026: CSV Process Event Search

- Created a separate process event search module (`event_search.py`).
- Implemented searching of recorded process events from the CSV log.
- Added partial process-name matching.
- Implemented case-insensitive searching.
- Displayed matching timestamps, process names, and process IDs.
- Added a message when no matching records are found.
- Tested the search feature with different process names.

### Day 8 – 22 December 2026: Process Activity Report

- Created a process activity report module (`event_report.py`).
- Implemented total process event counting.
- Added unique process counting.
- Implemented process-wise event frequency statistics.
- Identified the most frequently recorded process.
- Generated a summary using the existing CSV event log.
- Successfully tested the report with 288 recorded events and 31 unique processes.

### Current Project Status

KernelGuard currently supports:

- eBPF-based process execution monitoring.
- Process ID and process name detection.
- Timestamp-based event display.
- CSV event logging.
- Process-name filtering.
- Rule-based INFO and WARNING severity classification.
- Process event statistics and monitoring summary.

**Note:** Severity classification currently uses a simple process-name watchlist. It is not a full malware detection or runtime enforcement system.
