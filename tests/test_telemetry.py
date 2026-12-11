
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Purpose:
Validate visual telemetry and performance calculations.
"""

import unittest
import numpy as np

from unittest.mock import patch
from mateo.telemetry import Telemetry


class TestTelemetry(unittest.TestCase):

    def test_initial_statistics(self):

        telemetry = Telemetry()
        statistics = telemetry.get_statistics()

        # Verify initial measurements
        self.assertEqual(statistics["frame_count"], 0)
        self.assertEqual(statistics["fps"], 0.0)

    def test_frame_statistics(self):

        telemetry = Telemetry()

        # Create a simulated image
        frame = np.zeros((720, 1280, 3), dtype=np.uint8)

        # Simulate a 10 millisecond acquisition
        telemetry.update(frame, 0.01)

        statistics = telemetry.get_statistics()

        # Verify recorded measurements
        self.assertEqual(statistics["width"], 1280)
        self.assertEqual(statistics["height"], 720)
        self.assertEqual(statistics["frame_count"], 1)
        self.assertAlmostEqual(statistics["acquisition_ms"], 10.0)

    @patch("mateo.telemetry.time.perf_counter")
    def test_frame_rate(self, mock_time):

        # Simulate two frames captured 0.05 seconds apart
        mock_time.side_effect = [0.0, 0.05, 0.10, 0.15]

        telemetry = Telemetry()

        frame = np.zeros((720, 1280, 3), dtype=np.uint8)

        telemetry.update(frame, 0.01)
        telemetry.update(frame, 0.01)

        statistics = telemetry.get_statistics()

        # Verify calculated frame rate
        self.assertAlmostEqual(statistics["fps"], 20.0)


if __name__ == "__main__":
    unittest.main()
