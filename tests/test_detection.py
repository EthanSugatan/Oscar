
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Object Detection Testing
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Validate neural network integration, image
preprocessing, prediction decoding, confidence
filtering, and structured object observations.
"""

import unittest
import numpy as np

from unittest.mock import patch
from mateo.detection import ObjectDetector


class TestObjectDetector(unittest.TestCase):

    def setUp(self):

        # Simulate neural network initialization
        with patch("mateo.detection.cv2.dnn.readNetFromONNX"):

            self.detector = ObjectDetector()

        # Establish a simulated camera frame
        self.frame = np.zeros(
            (720, 1280, 3),
            dtype=np.uint8
        )

        # Establish an empty prediction array
        self.output = np.zeros(
            (1, 3549, 85),
            dtype=np.float32
        )

    def test_class_count(self):

        # Verify the number of COCO object categories
        self.assertEqual(
            len(self.detector._classes),
            80
        )

    def test_prediction_grid(self):

        # Verify prediction grid dimensions
        self.assertEqual(
            self.detector._grid.shape,
            (3549, 2)
        )

        self.assertEqual(
            self.detector._strides.shape,
            (3549, 1)
        )

    def test_preprocessing_dimensions(self):

        blob, scale = self.detector.preprocess(
            self.frame
        )

        # Verify neural network input dimensions
        self.assertEqual(
            blob.shape,
            (1, 3, 416, 416)
        )

        self.assertEqual(blob.dtype, np.float32)

    def test_preprocessing_scale(self):

        blob, scale = self.detector.preprocess(
            self.frame
        )

        # Verify aspect ratio preservation
        self.assertAlmostEqual(
            scale,
            416 / 1280
        )

        # Verify the image and padded regions
        self.assertEqual(blob[0, 0, 0, 0], 0)
        self.assertEqual(blob[0, 0, 415, 415], 114)

    def test_empty_predictions(self):

        detections = self.detector.postprocess(
            self.output,
            1.0,
            (416, 416, 3)
        )

        # Verify rejection of empty predictions
        self.assertEqual(len(detections), 0)

    def test_confidence_filter(self):

        # Establish a low-confidence prediction
        self.output[0, 0, 4] = 0.1
        self.output[0, 0, 5] = 0.2

        detections = self.detector.postprocess(
            self.output,
            1.0,
            (416, 416, 3)
        )

        # Verify rejection of weak detections
        self.assertEqual(len(detections), 0)

    def test_object_decoding(self):

        # Establish a simulated person prediction
        index = 10 * 52 + 12

        self.output[0, index, :4] = [
            0.5,
            0.5,
            np.log(4),
            np.log(2)
        ]

        self.output[0, index, 4] = 0.9
        self.output[0, index, 5] = 0.9

        detections = self.detector.postprocess(
            self.output,
            1.0,
            (416, 416, 3)
        )

        # Verify decoded object information
        self.assertEqual(len(detections), 1)

        detection = detections[0]

        self.assertEqual(detection["label"], "person")
        self.assertAlmostEqual(
            detection["confidence"],
            0.81,
            places=5
        )

        self.assertEqual(detection["x"], 84)
        self.assertEqual(detection["y"], 76)
        self.assertEqual(detection["width"], 32)
        self.assertEqual(detection["height"], 16)

    def test_unexpected_output_shape(self):

        # Reject models that do not expose the expected raw prediction grid.
        output = np.zeros((1, 1, 85), dtype=np.float32)

        with self.assertRaisesRegex(RuntimeError, "Unexpected model output"):
            self.detector.postprocess(output, 1.0, (416, 416, 3))

    def test_box_clipping(self):

        # This prediction extends beyond the top and left image boundaries.
        self.output[0, 0, :6] = [
            0.5, 0.5, np.log(4), np.log(4), 0.9, 0.9
        ]
        detections = self.detector.postprocess(
            self.output, 1.0, (416, 416, 3)
        )

        self.assertEqual(len(detections), 1)
        detection = detections[0]
        self.assertEqual(
            (detection["x"], detection["y"],
             detection["width"], detection["height"]),
            (0, 0, 20, 20)
        )

    def test_overlapping_different_classes_are_retained(self):

        # Identical boxes from different classes must survive class-aware NMS.
        first = 10 * 52 + 12
        second = first + 1
        self.output[0, first, :4] = [
            0.5, 0.5, np.log(4), np.log(2)
        ]
        self.output[0, second, :4] = [
            -0.5, 0.5, np.log(4), np.log(2)
        ]
        self.output[0, first, 4:6] = [0.9, 0.9]
        self.output[0, second, 4] = 0.8
        self.output[0, second, 6] = 0.8
        detections = self.detector.postprocess(
            self.output, 1.0, (416, 416, 3)
        )

        self.assertEqual(len(detections), 2)
        self.assertEqual(
            {detection["label"] for detection in detections},
            {"person", "bicycle"}
        )

    def test_duplicate_suppression(self):

        # Establish two overlapping person predictions
        first = 10 * 52 + 12
        second = first + 1

        self.output[0, first, :4] = [
            0.5,
            0.5,
            np.log(4),
            np.log(2)
        ]

        self.output[0, second, :4] = [
            -0.5,
            0.5,
            np.log(4),
            np.log(2)
        ]

        self.output[0, first, 4:6] = [0.9, 0.9]
        self.output[0, second, 4:6] = [0.8, 0.8]

        detections = self.detector.postprocess(
            self.output,
            1.0,
            (416, 416, 3)
        )

        # Verify redundant predictions are removed
        self.assertEqual(len(detections), 1)


if __name__ == "__main__":
    unittest.main()
