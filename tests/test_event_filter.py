import sys
import os

sys.path.insert(0, os.path.abspath("src"))

from event_filter import filter_process_event


def test_event_filter():

    assert filter_process_event("python3") is True
    assert filter_process_event("python3", "python3") is True
    assert filter_process_event("Python3", "python3") is True
    assert filter_process_event("bash", "python3") is False

    print("All process filter tests passed!")


if __name__ == "__main__":
    test_event_filter()
