"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Application Integration Testing
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Exercise the real processing, detection decoding, telemetry,
and display together, with simulated camera and network input.
No webcam, model binary, or visible window is required.
"""

import unittest
from unittest.mock import patch

import cv2
import numpy as np

import main as application
from mateo.display import Display


class TestApplication(unittest.TestCase):

    def setUp(self):

        # Simulate acquisition while retaining real downstream algorithms.
        self.frame = np.zeros((96, 128, 3), dtype=np.uint8)
        self.camera_type = self.enterContext(patch("main.Camera"))
        self.camera = self.camera_type.return_value
        self.camera.read_frame.side_effect = self.frame.copy

        # Supply a synthetic raw YOLOX prediction instead of loading weights.
        self.loader = self.enterContext(
            patch("mateo.detection.cv2.dnn.readNetFromONNX")
        )
        self.network = self.loader.return_value
        output = np.zeros((1, 3549, 85), dtype=np.float32)
        output[0, 0, :6] = [0.5, 0.5, 0.0, 0.0, 0.9, 0.9]
        self.network.forward.return_value = output

        # Keep rendering active while replacing native window operations.
        self.imshow = self.enterContext(patch("main.cv2.imshow"))
        self.keyboard = self.enterContext(patch("main.cv2.waitKey"))
        self.close_windows = self.enterContext(
            patch("main.cv2.destroyAllWindows")
        )
        self.console = self.enterContext(patch("builtins.print"))
        self.show_frame = self.enterContext(
            patch.object(
                Display,
                "show_frame",
                autospec=True,
                side_effect=Display.show_frame
            )
        )

    def _run_keys(self, keys):

        # End each finite keyboard sequence explicitly with q.
        self.keyboard.side_effect = [ord(key) for key in keys]
        application.main()

    def _displayed_modes(self):

        # The first argument is the Display instance in the bound method.
        modes = [call.args[3] for call in self.show_frame.call_args_list]

        return modes

    def _assert_shutdown(self):

        self.camera.release.assert_called_once_with()
        self.close_windows.assert_called_once_with()

    def test_all_modes_and_detector_reuse(self):

        self._run_keys("123456616q")

        # Confirm that all six modes reach real processing and rendering.
        self.assertEqual(
            self._displayed_modes(),
            [
                "RAW", "RAW", "GRAYSCALE", "GAUSSIAN", "SOBEL",
                "MOTION", "OBJECTS", "OBJECTS", "RAW", "OBJECTS"
            ]
        )
        self.assertEqual(self.imshow.call_count, 10)

        # Check grayscale output and the structured reference observation.
        calls = self.show_frame.call_args_list
        self.assertEqual(calls[2].args[1].ndim, 2)
        detection = calls[6].args[5][0]
        self.assertEqual(detection["label"], "person")
        self.assertAlmostEqual(detection["confidence"], 0.81, places=5)
        self.assertGreaterEqual(calls[6].args[6], 0.0)

        # Repeated visits to mode 6 must reuse the same loaded network.
        self.loader.assert_called_once()
        self.assertEqual(self.network.forward.call_count, 3)
        self._assert_shutdown()

    def test_classical_modes_do_not_load_weights(self):

        self._run_keys("2345q")

        self.assertEqual(
            self._displayed_modes(),
            ["RAW", "GRAYSCALE", "GAUSSIAN", "SOBEL", "MOTION"]
        )
        self.loader.assert_not_called()
        self._assert_shutdown()

    def test_missing_weights_preserve_current_mode(self):

        self.loader.side_effect = cv2.error("Model unavailable")
        self._run_keys("6q")

        self.assertEqual(self._displayed_modes(), ["RAW", "RAW"])
        self.network.forward.assert_not_called()
        self._assert_shutdown()

    def test_model_loading_can_be_retried(self):

        self.loader.side_effect = [
            cv2.error("Model unavailable"), self.network
        ]
        self._run_keys("66q")

        self.assertEqual(self._displayed_modes(), ["RAW", "RAW", "OBJECTS"])
        self.assertEqual(self.loader.call_count, 2)
        self.network.forward.assert_called_once_with()
        self._assert_shutdown()

    def test_frame_failure_releases_resources(self):

        self.camera.read_frame.side_effect = RuntimeError("Camera disconnected")
        application.main()

        self.show_frame.assert_not_called()
        self._assert_shutdown()

    def test_camera_initialization_failure_closes_windows(self):

        self.camera_type.side_effect = RuntimeError("Camera unavailable")
        application.main()

        self.camera.release.assert_not_called()
        self.close_windows.assert_called_once_with()

    def test_inference_failure_releases_resources(self):

        self.network.forward.side_effect = cv2.error("Inference failed")
        self._run_keys("6")

        self.assertEqual(self._displayed_modes(), ["RAW"])
        self.network.forward.assert_called_once_with()
        self._assert_shutdown()


if __name__ == "__main__":
    unittest.main()
