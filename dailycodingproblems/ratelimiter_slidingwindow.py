#Ratelimiting algorithm
#Time complexity - O(1)
#Space complexity - O(1)
import time

class SlidingWindowCounter:
    def __init__(self, window_size, limit):
        self.window_size = window_size  # In seconds
        self.limit = limit
        self.current_window_start = time.time()
        self.prev_count = 0
        self.curr_count = 0

    def allow_request(self):
        now = time.time()
        
        # Check if we've moved into a new window
        if now >= self.current_window_start + self.window_size:
            # If more than one full window passed, reset previous count to 0
            if now >= self.current_window_start + (2 * self.window_size):
                self.prev_count = 0
            else:
                # The old current becomes the new previous
                self.prev_count = self.curr_count
            
            self.curr_count = 0
            self.current_window_start = now

        # Calculate overlap weight
        elapsed = now - self.current_window_start
        # Weight represents how much of the previous window is still relevant
        weight = (self.window_size - elapsed) / self.window_size
        
        # Estimate total requests in the last 'window_size' period
        estimated_count = (self.prev_count * weight) + self.curr_count

        if estimated_count < self.limit:
            self.curr_count += 1
            return True
        
        return False

# Quick Test
limiter = SlidingWindowCounter(window_size=60, limit=100) # 100 requests per minute
print(f"Request allowed: {limiter.allow_request()}")
