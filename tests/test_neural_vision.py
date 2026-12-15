
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Independent Neural Vision Testing
Date Created: 2026-12-10

Purpose:
Validate neural vision preprocessing, classification,
model compatibility, and application integration.

No physical webcam or trained model binary is required.
"""

import unittest
import cv2
import numpy as np

from unittest.mock import patch

from mateo.neural.classifier import Classifier
from mateo.neural_vision import NeuralVision

import main as application


class TestNeuralVision(unittest.TestCase):

    def setUp(self):

        # Establish a simulated classification model
        self.model = Classifier(
            (576, 4),
            seed=42
        )

        # Remove randomized parameters
        self.model.weights[0][:] = 0.0
        self.model.biases[0][:] = 0.0

        # Simulate successful model loading
        with patch(
            "mateo.neural_vision.Classifier.load",
            return_value=self.model
        ):

            self.vision = NeuralVision()

        # Establish a synthetic camera frame
        self.frame = np.zeros(
            (240, 320, 3),
            dtype=np.uint8
        )

        # Draw a centered circular object
        cv2.circle(
            self.frame,
            (160, 120),
            40,
            (255, 255, 255),
            -1
        )

    def test_region_dimensions(self):

        region, bounds = self.vision.get_region(
            self.frame
        )

        self.assertEqual(
            region.shape,
            (132, 132, 3)
        )

        self.assertEqual(bounds["size"], 132)
        self.assertEqual(bounds["x"], 94)
        self.assertEqual(bounds["y"], 54)

    def test_blank_image_rejection(self):

        blank = np.full(
            (240, 320, 3),
            255,
            dtype=np.uint8
        )

        observation = self.vision.classify(
            blank
        )

        self.assertEqual(
            observation["label"],
            "NO VALID SHAPE"
        )

        self.assertIsNone(
            observation["probabilities"]
        )

    def test_polarity_invariance(self):

        # Establish opposite-polarity images
        region, bounds = self.vision.get_region(
            self.frame
        )

        inverted = 255 - region

        first, first_preview = (
            self.vision.preprocess(region)
        )

        second, second_preview = (
            self.vision.preprocess(inverted)
        )

        self.assertIsNotNone(first)
        self.assertIsNotNone(second)

        self.assertEqual(first.shape, (1, 576))

        np.testing.assert_allclose(
            first,
            second,
            atol=1e-8
        )

    def test_confident_classification(self):

        # Configure a strong simulated circle prediction
        self.model.biases[0][0] = 10.0

        observation = self.vision.classify(
            self.frame
        )

        self.assertEqual(
            observation["label"],
            "Circle"
        )

        self.assertEqual(
            observation["class_id"],
            0
        )

        self.assertGreater(
            observation["confidence"],
            0.99
        )

        self.assertAlmostEqual(
            np.sum(observation["probabilities"]),
            1.0
        )

        # Verify rendering preserves the input frame
        original = self.frame.copy()

        rendered = self.vision.render(
            self.frame,
            observation
        )

        self.assertEqual(
            rendered.shape,
            original.shape
        )

        np.testing.assert_array_equal(
            self.frame,
            original
        )

    def test_uncertain_classification(self):

        # Equal logits produce equal class probabilities
        observation = self.vision.classify(
            self.frame
        )

        self.assertEqual(
            observation["label"],
            "UNCERTAIN"
        )

        self.assertIsNone(
            observation["class_id"]
        )

        self.assertAlmostEqual(
            observation["confidence"],
            0.25
        )

    def test_incompatible_model(self):

        # Establish a model with incorrect input dimensions
        incompatible = Classifier((10, 4))

        with patch(
            "mateo.neural_vision.Classifier.load",
            return_value=incompatible
        ):

            with self.assertRaises(ValueError):

                NeuralVision()


class TestNeuralVisionIntegration(unittest.TestCase):

    def test_mode_switching_and_model_reuse(self):

        frame = np.zeros(
            (96, 128, 3),
            dtype=np.uint8
        )

        # Simulate camera hardware
        with (
            patch("main.Camera") as camera_type,
            patch("main.NeuralVision") as vision_type,
            patch("main.cv2.imshow"),
            patch("main.cv2.destroyAllWindows"),
            patch("main.cv2.waitKey") as keyboard,
            patch("builtins.print")
        ):

            camera = camera_type.return_value
            camera.read_frame.side_effect = frame.copy

            vision = vision_type.return_value
            vision.render.return_value = frame

            # Enter Neural Vision, leave, return and terminate
            keyboard.side_effect = [
                ord("7"),
                ord("1"),
                ord("7"),
                ord("q")
            ]

            application.main()

            # Verify that the model was loaded only once
            vision_type.assert_called_once()

            # Verify two neural vision observations
            self.assertEqual(
                vision.classify.call_count,
                2
            )

            self.assertEqual(
                vision.render.call_count,
                2
            )

            # Verify proper hardware shutdown
            camera.release.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
