# Problem to mock aggreagating and adding metrics to a buffer to be stored in a timeseries DB.

import time
import threading
from collections import deque
from typing import List

def mock_send_to_tsdb(batch):
    """Mock function simulating a network call to a TSDB."""
    """ToFlush {len(batch)} metrics to TSDB."""

class MetricsBuffer:
    def __init__(self, flush_threshold: int = 1000, max_buffer_size: int = 10000, allowed_tag_keys: List[str] = None):
        self.buffer = deque()
        self.flush_threshold = flush_threshold
        self.max_buffer_size = max_buffer_size
        self.lock = threading.Lock()
        if allowed_tag_keys is None:
            self.allowed_tag_keys = {"env", "region", "status_code", "method"}
        else:
            self.allowed_tag_keys = set(allowed_tag_keys)
        self._flushing = False

    def add_metric(self, metric_name: str, value: float, tags: List[str]):
        """
        Adds a metric to the local queue. 
        """
        if len(self.buffer) >= self.max_buffer_size:
            # We are dropping data rather than crashing the whole application
            print("Warning: Metrics buffer is full. Dropping metric.")
            return

        timestamp = int(time.time())
        
        validated_tags = []
        for tag in tags:
            separator = "=" if "=" in tag else ":"
            if separator in tag:
                tag_key = tag.split(separator, 1)[0]
                if tag_key in self.allowed_tag_keys:
                    validated_tags.append(tag)

        metric_data = {
            "name": metric_name,
            "value": value,
            "timestamp": timestamp,
            "tags": sorted(validated_tags)
        }
        
        should_trigger = False
        
        with self.lock:
            self.buffer.append(metric_data)
            
            if len(self.buffer) >= self.flush_threshold and not self._flushing:
                self._flushing = True
                should_trigger = True
                
        # Trigger the flush outside the lock to keep lock time short
        if should_trigger:
            self.trigger_flush()

    def trigger_flush(self):
        """
        Spawns a background thread to flush metrics to the TSDB safely.
        """
        with self.lock:
            if not self.buffer:
                self._flushing = False
                return
            
            to_flush = list(self.buffer)
            self.buffer.clear()
            
        # Spawn exactly one thread to handle this batch
        thread = threading.Thread(target=self._flush_worker, args=(to_flush,), daemon=True)
        thread.start()
        
    def _flush_worker(self, batch):
        """
        Background worker that performs the flush with retries and backpressure.
        """
        max_retries = 3
        base_backoff = 1.0  # seconds

        for attempt in range(max_retries):
            try:
                mock_send_to_tsdb(batch)
                batch = None  # Success, clear batch
                break
            except Exception as e:
                print(f"Error flushing metrics (attempt {attempt + 1}/{max_retries}): {e}")
                time.sleep(base_backoff * (2 ** attempt))
                
        # If the batch STILL exists here, all network retries failed.
        if batch is not None:
            print("Failed to flush batch. Pushing metrics back to buffer to avoid data loss.")
            with self.lock:
                # Prepend the failed metrics back to the left of the queue
                self.buffer.extendleft(reversed(batch))

        # Check if we should immediately trigger another flush
        should_retrigger = False
        with self.lock:
            self._flushing = False
            if len(self.buffer) >= self.flush_threshold:
                self._flushing = True
                should_retrigger = True
                
        if should_retrigger:
            self.trigger_flush()
