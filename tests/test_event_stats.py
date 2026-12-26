import sys
import os

sys.path.insert(0, os.path.abspath("src"))

from event_stats import EventStatistics


def test_event_statistics():

    stats = EventStatistics()

    stats.update("INFO")
    stats.update("INFO")
    stats.update("WARNING")

    assert stats.total_events == 3
    assert stats.info_events == 2
    assert stats.warning_events == 1

    print("All event statistics tests passed!")


if __name__ == "__main__":
    test_event_statistics()
