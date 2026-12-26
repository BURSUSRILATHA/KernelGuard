import sys
import os

sys.path.insert(0, os.path.abspath("src"))

from event_severity import classify_process_severity


def test_event_severity():

    assert classify_process_severity("python3") == "INFO"
    assert classify_process_severity("bash") == "INFO"
    assert classify_process_severity("nc") == "WARNING"
    assert classify_process_severity("nmap") == "WARNING"

    print("All event severity tests passed!")


if __name__ == "__main__":
    test_event_severity()
