
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Purpose:
Validate camera initialization, frame acquisition,
error handling, and hardware resource management.
"""

import unittest
import numpy as np

from unittest.mock import patch
from mateo.camera import Camera


class TestCamera(unittest.TestCase):

    @patch("mateo.camera.cv2.VideoCapture")
    def test_initialization(self, mock_capture):

        # Simulate successful camera initialization
        mock_capture.return_value.isOpened.return_value = True

        camera = Camera()

        # Verify that the camera was initialized
        mock_capture.assert_called_once_with(0)

        camera.release()

    @patch("mateo.camera.cv2.VideoCapture")
    def test_frame_acquisition(self, mock_capture):

        # Create a simulated image frame
        test_frame = np.zeros((720, 1280, 3), dtype=np.uint8)

        mock_capture.return_value.isOpened.return_value = True
        mock_capture.return_value.read.return_value = (
            True, test_frame
        )

        # Acquire the simulated frame
        camera = Camera()
        frame = camera.read_frame()

        # Verify frame dimensions
        self.assertEqual(frame.shape, (720, 1280, 3))

        # Verify frame contents
        np.testing.assert_array_equal(frame, test_frame)

        camera.release()

    @patch("mateo.camera.cv2.VideoCapture")
    def test_initialization_failure(self, mock_capture):

        # Simulate an unavailable camera
        mock_capture.return_value.isOpened.return_value = False

        # Verify that the error is handled
        with self.assertRaises(RuntimeError):
            Camera()

        mock_capture.return_value.release.assert_called_once()

    @patch("mateo.camera.cv2.VideoCapture")
    def test_acquisition_failure(self, mock_capture):

        # Simulate unsuccessful frame acquisition
        mock_capture.return_value.isOpened.return_value = True
        mock_capture.return_value.read.return_value = (False, None)

        camera = Camera()

        # Verify that the error is handled
        with self.assertRaises(RuntimeError):
            camera.read_frame()

        camera.release()

    @patch("mateo.camera.cv2.VideoCapture")
    def test_camera_release(self, mock_capture):

        # Simulate successful initialization
        mock_capture.return_value.isOpened.return_value = True

        camera = Camera()
        camera.release()

        # Verify that hardware resources were released
        mock_capture.return_value.release.assert_called_once()


if __name__ == "__main__":
    unittest.main()

