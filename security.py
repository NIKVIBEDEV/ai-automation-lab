"""Local reference controls: bearer authentication and bounded global rate limiting."""
import hmac
import threading
import time
from collections import deque

class RateLimiter:
    def __init__(self, limit=10, window=60, clock=time.monotonic):
        if limit < 1 or window <= 0:
            raise ValueError("Invalid limits")
        self.limit, self.window, self.clock = limit, window, clock
        self.events = deque()
        self.lock = threading.Lock()

    def allow(self):
        with self.lock:
            now = self.clock()
            while self.events and now - self.events[0] >= self.window:
                self.events.popleft()
            if len(self.events) >= self.limit:
                return False
            self.events.append(now)
            return True

def authorized(header, token):
    return isinstance(token, str) and bool(token) and isinstance(header, str) and hmac.compare_digest(header.encode("utf-8"), ("Bearer " + token).encode("utf-8"))
