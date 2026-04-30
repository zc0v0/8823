import time

class GameTimer:
    def __init__(self):
        self._start_time = None
        self._elapsed_time = 0
        self._is_running = False
    
    def start(self):
        if not self._is_running:
            self._start_time = time.time()
            self._is_running = True
    
    def stop(self):
        if self._is_running:
            self._elapsed_time += time.time() - self._start_time
            self._is_running = False
    
    def reset(self):
        self._start_time = None
        self._elapsed_time = 0
        self._is_running = False
    
    def get_elapsed_time(self):
        if self._is_running:
            total = self._elapsed_time + (time.time() - self._start_time)
            return int(total)
        return int(self._elapsed_time)
    
    def is_running(self):
        return self._is_running
