import time

class Timer:

    def __init__(self):
        self.start_time = time.time()

    def get_countdown(self):

        elapsed = time.time() - self.start_time

        if elapsed < 1:
            return "3"

        elif elapsed < 2:
            return "2"

        elif elapsed < 3:
            return "1"

        else:
            return "SHOW"

    def is_finished(self):

        return (time.time() - self.start_time) > 3

    def reset(self):
        self.start_time = time.time()