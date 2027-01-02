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


### Day 9 – 23 December 2026: Severity-Based Event Filtering

- Created a separate severity filtering module (`severity_filter.py`).
- Implemented reading process records from the existing CSV event log.
- Reused the existing process severity classifier to determine INFO and WARNING levels.
- Added options to display INFO events or WARNING events.
- Displayed timestamps, process names, process IDs, and calculated severity for matching events.
- Added matching event counts and messages when no events match the selected severity.
- Tested INFO filtering, WARNING filtering, and invalid menu input.

### Day 10 – 24 December 2026: Process Activity Report Export

- Enhanced the existing process activity report module (`event_report.py`).
- Implemented automatic text-file export of process activity reports.
- Included total process event counts and unique process counts.
- Added process-wise event frequency details.
- Identified the most frequently recorded process.
- Saved the generated report to `logs/process_activity_report.txt`.
- Updated `.gitignore` to exclude generated CSV and TXT report files.
- Tested the report export successfully using 288 events and 31 unique processes.

### Day 11 – 25 December 2026: Project Documentation Improvement

- Reviewed the existing KernelGuard README.
- Updated the development progress documentation.
- Added descriptions of the Day 9 and Day 10 features.
- Improved the project development history for final review.
- ### Day 12 – 26 December 2026: Additional Testing and Validation

- Created a separate `tests` directory.
- Added test cases for process severity classification.
- Added test cases for process-name filtering.
- Added test cases for event statistics.
- Successfully executed all three test modules.
- Verified Python syntax compilation for source and test files.
- Committed and pushed the testing updates to GitHub.

### Day 13 – 27 December 2026: Process Event Date Filtering

- Created a separate date filtering module (`date_filter.py`).
- Implemented filtering of recorded process events using start and end dates.
- Displayed matching timestamps, process names, and process IDs.
- Added validation for incorrect date formats.
- Prevented invalid date ranges where the start date is after the end date.
- Tested the feature successfully using the existing CSV event log.
- Committed and pushed the changes to GitHub.
- ### Day 14 – 28 December 2026: Process Event Sorting

- Created a separate process event sorting module (`event_sort.py`).
- Implemented sorting by timestamp in ascending order.
- Implemented alphabetical sorting by process name.
- Implemented numerical sorting by process ID (PID).
- Added a menu-based interface for selecting sorting options.
- Tested all three sorting methods using 288 recorded process events.
- Verified Python syntax compilation successfully.
- Committed and pushed the changes to GitHub.
- ### Day 15 – 29 December 2026: Process Event JSON Export

- Created a separate JSON export module (`event_export.py`).
- Implemented conversion of recorded CSV process events into JSON format.
- Successfully exported 288 process events.
- Validated the generated JSON file.
- Verified exported event records.
- Updated `.gitignore` to exclude generated JSON log files.
- Verified Python syntax compilation successfully.
- Committed and pushed the changes to GitHub.
- ### Day 16 – 30 December 2026: Process Event JSON Search

- Created a separate JSON search module (`json_search.py`).
- Implemented process-name searching in the existing JSON event log.
- Added case-insensitive partial matching.
- Displayed matching timestamps, process names, and process IDs (PID).
- Added a message for searches with no matching records.
- Tested lowercase, uppercase, and non-matching search terms.
- Successfully verified 13 matching Python process events.
- Verified Python syntax compilation successfully.
- Committed and pushed the changes to GitHub.
- ### Day 17 – 31 December 2026: JSON Log Validation

- Created a separate JSON validation module (`json_validator.py`).
- Implemented JSON log file loading and validation.
- Checked the JSON structure to ensure it contains a list of events.
- Verified required fields: Timestamp, Process Name, and PID.
- Counted valid and invalid event records.
- Tested the validator using 288 process event records.
- Successfully validated all 288 records with zero invalid records.
- Verified Python syntax compilation successfully.
- Committed and pushed the changes to GitHub.
- ### Day 18 – 1 January 2027: JSON Event Statistics

- Created a separate JSON statistics module (`json_stats.py`).
- Implemented analysis of recorded JSON process events.
- Displayed total event records and valid process records.
- Calculated the number of unique process names.
- Generated process-wise event counts.
- Identified the most frequently recorded process.
- Tested successfully using 288 JSON records and 31 unique process names.
- Identified `wslpath` as the most frequent process with 93 events.
- Verified Python syntax compilation successfully.
- Committed and pushed the changes to GitHub.
- ### Day 19 – 2 January 2027: JSON Event Filtering

- Created a separate JSON filtering module (`json_filter.py`).
- Implemented process-name filtering from the JSON event log.
- Added case-insensitive partial matching.
- Displayed matching timestamps, process names, and PIDs.
- Displayed the total number of matching events.
- Added handling for searches with no matching records.
- Tested lowercase, uppercase, and non-matching search terms.
- Successfully verified 13 matching Python process events.
- Verified Python syntax compilation successfully.
- Committed and pushed the changes to GitHub.

## Current Project Status

- Project Name: KernelGuard – eBPF-Powered Runtime Security Sandbox
- Development Progress: 13 Days Completed
- GitHub Repository: [KernelGuard](https://github.com/BURSUSRILATHA/KernelGuard)
- Completed Features:
  - eBPF-based process execution monitoring
  - Process ID and name capture
  - CSV event logging
  - Process-name filtering
  - Rule-based severity classification
  - Event statistics and monitoring summary
  - CSV process event search
  - Process activity report
  - Severity-based event filtering
  - Text file report export
  - README documentation updates
  - Additional testing and validation
  - Process event date filtering

- GitHub Status: Changes successfully pushed to the main branch.
- Working Tree: Clean
- Remaining Project Work: Further development, testing, documentation, project report, and final presentation.
### Implemented Features

1. eBPF-based process execution monitoring.
2. Process ID and process name capture.
3. CSV-based process event logging.
4. Process-name filtering.
5. Rule-based severity classification.
6. Process event statistics and monitoring summary.
7. CSV process event searching.
8. Process activity reporting.
9. Severity-based event filtering.
10. Process activity report export to a text file.

### Next Steps

- Improve project documentation.
- Perform additional testing.
- Prepare the final project report.
- Prepare the project presentation.
- Complete the final project demonstration.
**Note:** Severity classification currently uses a simple process-name watchlist. It is not a full malware detection or runtime enforcement system.
