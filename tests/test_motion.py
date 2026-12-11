
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Motion Detection Testing
Date Created: 2026-12-10

Purpose:
Validate motion detection, thresholding,
noise rejection, and short-term visual memory.
"""

import unittest
import numpy as np

from mateo.motion import MotionDetector


class TestMotionDetector(unittest.TestCase):

    def setUp(self):

        # Initialize the motion detector
        self.detector = MotionDetector(
            threshold=25,
            minimum_area=100
        )

        # Establish an empty test image
        self.frame = np.zeros(
            (100, 100),
            dtype=np.uint8
        )

    def test_initial_frame(self):

        # Acquire the first frame
        regions = self.detector.detect(self.frame)

        # Verify absence of a previous observation
        self.assertEqual(len(regions), 0)

    def test_stationary_scene(self):

        # Compare two identical frames
        self.detector.detect(self.frame)
        regions = self.detector.detect(self.frame)

        # Verify absence of motion
        self.assertEqual(len(regions), 0)

    def test_motion_detection(self):

        # Establish the initial visual observation
        self.detector.detect(self.frame)

        # Introduce a bright rectangular object
        changed_frame = self.frame.copy()
        changed_frame[30:60, 30:60] = 255

        regions = self.detector.detect(changed_frame)

        # Verify successful motion detection
        self.assertEqual(len(regions), 1)

        region = regions[0]

        # Verify that the bounding box contains the object
        self.assertLessEqual(region["x"], 30)
        self.assertLessEqual(region["y"], 30)

        self.assertGreaterEqual(
            region["x"] + region["width"],
            60
        )

        self.assertGreaterEqual(
            region["y"] + region["height"],
            60
        )

    def test_intensity_threshold(self):

        # Establish the initial visual observation
        self.detector.detect(self.frame)

        # Introduce a minor intensity change
        changed_frame = np.full(
            (100, 100),
            10,
            dtype=np.uint8
        )

        regions = self.detector.detect(changed_frame)

        # Verify rejection of insignificant changes
        self.assertEqual(len(regions), 0)

    def test_small_region_rejection(self):

        # Establish the initial visual observation
        self.detector.detect(self.frame)

        # Introduce an isolated noisy pixel
        changed_frame = self.frame.copy()
        changed_frame[50, 50] = 255

        regions = self.detector.detect(changed_frame)

        # Verify rejection of small motion regions
        self.assertEqual(len(regions), 0)

    def test_memory_reset(self):

        # Establish and clear short-term visual memory
        self.detector.detect(self.frame)
        self.detector.reset()

        changed_frame = np.full(
            (100, 100),
            255,
            dtype=np.uint8
        )

        regions = self.detector.detect(changed_frame)

        # Verify that outdated information is ignored
        self.assertEqual(len(regions), 0)

    def test_resolution_change(self):

        # Establish the initial visual observation
        self.detector.detect(self.frame)

        # Introduce an image with different dimensions
        changed_frame = np.zeros(
            (50, 50),
            dtype=np.uint8
        )

        regions = self.detector.detect(changed_frame)

        # Verify safe handling of resolution changes
        self.assertEqual(len(regions), 0)


if __name__ == "__main__":
    unittest.main()
