
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Visual Processing
Version: 0.0.2
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Implement optimized mathematical image processing
and visual feature extraction algorithms.
"""

import numpy as np


class ImageProcessor:

    def __init__(self):

        # Define the Gaussian smoothing kernel
        self._gaussian_kernel = np.array([
            [1, 2, 1],
            [2, 4, 2],
            [1, 2, 1]
        ], dtype=np.float32) / 16

        # Define the horizontal Sobel kernel
        self._sobel_x = np.array([
            [-1, 0, 1],
            [-2, 0, 2],
            [-1, 0, 1]
        ], dtype=np.float32)

        # Define the vertical Sobel kernel
        self._sobel_y = np.array([
            [-1, -2, -1],
            [0, 0, 0],
            [1, 2, 1]
        ], dtype=np.float32)

    def grayscale(self, frame):

        # Extract individual color channels
        blue = frame[:, :, 0].astype(np.float32)
        green = frame[:, :, 1].astype(np.float32)
        red = frame[:, :, 2].astype(np.float32)

        # Calculate weighted image intensity
        gray = (
            0.114 * blue
            + 0.587 * green
            + 0.299 * red
        )

        # Convert to an 8-bit image
        gray = np.rint(gray).astype(np.uint8)

        return gray

    def apply_kernel(self, image, kernel):

        # Retrieve image and kernel dimensions
        height, width = image.shape
        kernel_height, kernel_width = kernel.shape

        # Calculate padding dimensions
        pad_height = kernel_height // 2
        pad_width = kernel_width // 2

        # Extend image boundaries
        padded_image = np.pad(
            image.astype(np.float32),
            (
                (pad_height, pad_height),
                (pad_width, pad_width)
            ),
            mode="edge"
        )

        # Initialize the output image
        result = np.zeros(
            (height, width),
            dtype=np.float32
        )

        # Apply each kernel coefficient
        for row in range(kernel_height):

            for column in range(kernel_width):

                region = padded_image[
                    row:row + height,
                    column:column + width
                ]

                result += region * kernel[row, column]

        return result

    def gaussian_blur(self, image):

        # Convert to prevent integer overflow
        image = image.astype(np.uint16)

        # Extend image boundaries
        padded = np.pad(
            image,
            ((1, 1), (1, 1)),
            mode="edge"
        )

        # Apply horizontal Gaussian filtering
        horizontal = (
            padded[:, :-2]
            + 2 * padded[:, 1:-1]
            + padded[:, 2:]
        )

        # Apply vertical Gaussian filtering
        vertical = (
            horizontal[:-2, :]
            + 2 * horizontal[1:-1, :]
            + horizontal[2:, :]
        )

        # Normalize the filtered image
        blurred = np.rint(
            vertical.astype(np.float32) / 16
        )

        # Convert to an 8-bit image
        blurred = blurred.astype(np.uint8)

        return blurred

    def sobel_edges(self, image):

        # Convert to support negative gradient values
        image = image.astype(np.int16)

        # Extend image boundaries
        padded = np.pad(
            image,
            ((1, 1), (1, 1)),
            mode="edge"
        )

        # Calculate horizontal intensity differences
        difference_x = (
            padded[:, 2:] - padded[:, :-2]
        )

        # Apply vertical smoothing
        gradient_x = (
            difference_x[:-2, :]
            + 2 * difference_x[1:-1, :]
            + difference_x[2:, :]
        )

        # Calculate vertical intensity differences
        difference_y = (
            padded[2:, :] - padded[:-2, :]
        )

        # Apply horizontal smoothing
        gradient_y = (
            difference_y[:, :-2]
            + 2 * difference_y[:, 1:-1]
            + difference_y[:, 2:]
        )

        # Calculate gradient magnitude
        magnitude = np.hypot(
            gradient_x,
            gradient_y,
            dtype=np.float32
        )

        # Convert gradients to display intensity
        edges = np.clip(
            np.rint(magnitude),
            0,
            255
        ).astype(np.uint8)

        return edges

    def process(self, frame, mode):

        # Select the requested processing mode
        if mode == 1:
            result = frame

        elif mode == 2:
            result = self.grayscale(frame)

        elif mode == 3:
            gray = self.grayscale(frame)
            result = self.gaussian_blur(gray)

        elif mode == 4:
            gray = self.grayscale(frame)
            blurred = self.gaussian_blur(gray)
            result = self.sobel_edges(blurred)

        else:
            raise ValueError("Invalid processing mode.")

        return result
