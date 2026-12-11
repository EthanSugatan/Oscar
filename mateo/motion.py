
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Motion Detection
Version: 0.0.2
Date Created: 2026-12-10

Purpose:
Detect environmental movement through frame
differencing and motion region extraction.
"""

import cv2
import numpy as np


class MotionDetector:

    def __init__(self, threshold=25, minimum_area=500):

        # Establish motion detection parameters
        self._threshold = threshold
        self._minimum_area = minimum_area

        # Initialize short-term visual memory
        self._previous_frame = None

        # Define the morphological kernel
        self._kernel = np.ones(
            (3, 3),
            dtype=np.uint8
        )

    def detect(self, gray_frame):

        # Initialize detected motion regions
        regions = []

        # Verify that a comparable previous frame exists
        if (
            self._previous_frame is not None
            and self._previous_frame.shape == gray_frame.shape
        ):

            # Convert frames to signed integers
            current = gray_frame.astype(np.int16)
            previous = self._previous_frame.astype(np.int16)

            # Calculate absolute intensity differences
            difference = np.abs(current - previous)

            # Identify significant intensity changes
            motion_mask = np.where(
                difference > self._threshold,
                255,
                0
            ).astype(np.uint8)

            # Connect neighboring motion regions
            motion_mask = cv2.dilate(
                motion_mask,
                self._kernel,
                iterations=2
            )

            # Extract contours from the motion mask
            contours, hierarchy = cv2.findContours(
                motion_mask,
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE
            )

            # Analyze each detected motion region
            for contour in contours:

                area = cv2.contourArea(contour)

                # Ignore excessively small regions
                if area >= self._minimum_area:

                    x, y, width, height = cv2.boundingRect(
                        contour
                    )

                    # Calculate the bounding box center
                    center_x = x + width // 2
                    center_y = y + height // 2

                    # Organize motion region information
                    region = {
                        "x": x,
                        "y": y,
                        "width": width,
                        "height": height,
                        "center_x": center_x,
                        "center_y": center_y,
                        "area": area
                    }

                    regions.append(region)

        # Preserve the current frame for future comparison
        self._previous_frame = gray_frame.copy()

        return regions

    def reset(self):

        # Clear short-term visual memory
        self._previous_frame = None
