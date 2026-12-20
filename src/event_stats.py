class EventStatistics:

    def __init__(self):
        self.total_events = 0
        self.info_events = 0
        self.warning_events = 0

    def update(self, severity):
        self.total_events += 1

        if severity == "INFO":
            self.info_events += 1

        elif severity == "WARNING":
            self.warning_events += 1

    def display_summary(self):
        print("\n========== KERNELGUARD SUMMARY ==========")

        print(f"Total Events   : {self.total_events}")
        print(f"INFO Events    : {self.info_events}")
        print(f"WARNING Events : {self.warning_events}")

        print("==========================================")