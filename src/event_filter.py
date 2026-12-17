def filter_process_event(process_name, filter_name=None):
    """
    Check whether a process event matches the requested process name.
    """
    if filter_name is None:
        return True

    return process_name.lower() == filter_name.lower()
