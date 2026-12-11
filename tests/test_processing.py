
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Date Created: 2026-12-10

Purpose:
Validate mathematical image processing algorithms.
"""

import unittest
import numpy as np

from mateo.processing import ImageProcessor


class TestImageProcessor(unittest.TestCase):

    def setUp(self):

        # Initialize the image processor
        self.processor = ImageProcessor()

    def test_grayscale_black(self):

        frame = np.zeros((5, 5, 3), dtype=np.uint8)

        result = self.processor.grayscale(frame)

        # Verify black image intensity
        self.assertTrue(np.all(result == 0))

    def test_grayscale_white(self):

        frame = np.full((5, 5, 3), 255, dtype=np.uint8)

        result = self.processor.grayscale(frame)

        # Verify white image intensity
        self.assertTrue(np.all(result == 255))

    def test_grayscale_colors(self):

        # Establish blue, green, and red test pixels
        frame = np.array([
            [[255, 0, 0], [0, 255, 0], [0, 0, 255]]
        ], dtype=np.uint8)

        result = self.processor.grayscale(frame)

        expected = np.array(
            [[29, 150, 76]],
            dtype=np.uint8
        )

        # Verify weighted color intensity
        np.testing.assert_array_equal(result, expected)

    def test_grayscale_dimensions(self):

        frame = np.zeros(
            (720, 1280, 3),
            dtype=np.uint8
        )

        result = self.processor.grayscale(frame)

        # Verify single-channel image dimensions
        self.assertEqual(result.shape, (720, 1280))

    def test_gaussian_constant_image(self):

        image = np.full((5, 5), 100, dtype=np.uint8)

        result = self.processor.gaussian_blur(image)

        # Verify preservation of constant intensity
        np.testing.assert_array_equal(result, image)

    def test_gaussian_impulse(self):

        image = np.zeros((5, 5), dtype=np.uint8)
        image[2, 2] = 255

        result = self.processor.gaussian_blur(image)

        # Verify Gaussian kernel coefficients
        self.assertEqual(result[2, 2], 64)
        self.assertEqual(result[2, 1], 32)
        self.assertEqual(result[1, 1], 16)

    def test_sobel_constant_image(self):

        image = np.full((5, 5), 100, dtype=np.uint8)

        result = self.processor.sobel_edges(image)

        # Verify absence of edges
        self.assertTrue(np.all(result == 0))

    def test_sobel_vertical_edge(self):

        image = np.zeros((5, 5), dtype=np.uint8)
        image[:, 3:] = 40

        result = self.processor.sobel_edges(image)

        # Verify the expected gradient magnitude
        self.assertEqual(result[2, 2], 160)
        self.assertEqual(result[2, 0], 0)

    def test_raw_mode(self):

        frame = np.zeros((5, 5, 3), dtype=np.uint8)

        result = self.processor.process(frame, 1)

        # Verify preservation of raw visual information
        np.testing.assert_array_equal(result, frame)

    def test_invalid_mode(self):

        frame = np.zeros((5, 5, 3), dtype=np.uint8)

        # Verify invalid mode handling
        with self.assertRaises(ValueError):
            self.processor.process(frame, 99)


if __name__ == "__main__":
    unittest.main()
