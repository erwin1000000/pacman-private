from time import perf_counter
from tracemalloc import start


class StopWatch:
    def __init__(self):
        self.start_record = 0
        self.end_record = 0
        self.the_count = 0
        self.init = False
    def start(self):
        if not self.start_record:
            self.start_record = perf_counter()
            self.init = True

    def stop(self):
        if self.start_record:
            self.end_record = perf_counter()
            self.the_count += self.end_record - self.start_record 
            self.start_record = 0
            self.end_record = 0

    def count(self):
        if self.start_record:
            self.stop()
            self.start()
            return int(self.the_count)
