def classify_process_severity(process_name):
    """
    Classify process events based on a simple watchlist.
    """

    warning_processes = [
        "nc",
        "ncat",
        "netcat",
        "nmap"
    ]

    if process_name.lower() in warning_processes:
        return "WARNING"

    return "INFO"
