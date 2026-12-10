
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Purpose:
Measure and maintain visual acquisition
performance statistics.
"""

import time
from collections import deque


class Telemetry:

    def __init__(self):

        # Initialize performance measurements
        self._start_time = time.perf_counter()
        self._frame_count = 0
        self._fps = 0.0
        self._acquisition_time = 0.0
        self._width = 0
        self._height = 0

        # Store the timestamps of the 30 most recent frames
        self._frame_times = deque(maxlen=30)

    def update(self, frame, acquisition_time):

        # Record the current frame timestamp
        current_time = time.perf_counter()
        self._frame_times.append(current_time)

        # Update frame statistics
        self._frame_count += 1
        self._acquisition_time = acquisition_time

        # Retrieve actual image dimensions
        self._height, self._width = frame.shape[:2]

        # Calculate the rolling frame rate
        if len(self._frame_times) > 1:

            elapsed_time = (
                self._frame_times[-1] - self._frame_times[0]
            )

            if elapsed_time > 0:
                self._fps = (
                    (len(self._frame_times) - 1) / elapsed_time
                )

    def get_statistics(self):

        # Calculate total operational time
        uptime = time.perf_counter() - self._start_time

        # Organize performance statistics
        statistics = {
            "fps": self._fps,
            "width": self._width,
            "height": self._height,
            "acquisition_ms": self._acquisition_time * 1000,
            "frame_count": self._frame_count,
            "uptime": uptime
        }

        return statistics
