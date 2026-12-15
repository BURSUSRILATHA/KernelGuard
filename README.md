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

### Current Project Status
KernelGuard currently provides eBPF-based process execution monitoring with PID and process name detection and Python-based event display.
