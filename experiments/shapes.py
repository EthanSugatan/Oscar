
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Synthetic Visual Dataset
Date Created: 2026-12-10

Purpose:
Generate reproducible grayscale images containing
geometric shapes with randomized visual properties.

Classes:
0 - Circle
1 - Square
2 - Triangle
3 - Cross
"""

import cv2
import numpy as np


IMAGE_SIZE = 24

CLASS_NAMES = (
    "Circle",
    "Square",
    "Triangle",
    "Cross"
)


def generate_dataset(samples_per_class, seed):

    if samples_per_class < 1:

        raise ValueError(
            "Samples per class must be positive."
        )

    generator = np.random.default_rng(seed)

    # Establish balanced class labels
    labels = np.repeat(
        np.arange(len(CLASS_NAMES)),
        samples_per_class
    )

    # Allocate image storage
    images = np.empty(
        (len(labels), IMAGE_SIZE, IMAGE_SIZE),
        dtype=np.float64
    )

    # Establish normalized polygon coordinates
    templates = [

        None,

        np.array([
            [-1, -1],
            [1, -1],
            [1, 1],
            [-1, 1]
        ]) * 0.7071,

        np.array([
            [0, -1],
            [0.866, 0.5],
            [-0.866, 0.5]
        ]),

        np.array([
            [-0.35, -1],
            [0.35, -1],
            [0.35, -0.35],
            [1, -0.35],
            [1, 0.35],
            [0.35, 0.35],
            [0.35, 1],
            [-0.35, 1],
            [-0.35, 0.35],
            [-1, 0.35],
            [-1, -0.35],
            [-0.35, -0.35]
        ]) * 0.92
    ]

    # Generate individual training images
    for index, label in enumerate(labels):

        canvas = np.zeros(
            (IMAGE_SIZE, IMAGE_SIZE),
            dtype=np.uint8
        )

        # Randomize visual properties
        center = generator.integers(
            9, 15, size=2
        )

        radius = generator.uniform(5.5, 8.5)

        angle = generator.uniform(
            0, 2 * np.pi
        )

        brightness = int(
            generator.integers(155, 256)
        )

        # Draw a circular object
        if label == 0:

            cv2.circle(
                canvas,
                tuple(map(int, center)),
                int(round(radius)),
                brightness,
                -1,
                lineType=cv2.LINE_AA
            )

        # Draw a rotated polygon
        else:

            rotation = np.array([
                [np.cos(angle), -np.sin(angle)],
                [np.sin(angle), np.cos(angle)]
            ])

            points = (
                templates[label] @ rotation.T
            ) * radius + center

            points = np.rint(
                points
            ).astype(np.int32)

            cv2.fillPoly(
                canvas,
                [points],
                brightness,
                lineType=cv2.LINE_AA
            )

        # Normalize pixel intensities
        image = canvas.astype(np.float64) / 255.0

        # Introduce randomized image noise
        noise = generator.normal(
            0.0,
            0.035,
            canvas.shape
        )

        background = generator.uniform(
            0.0,
            0.08
        )

        # Restrict intensities to the valid range
        images[index] = np.clip(
            image + noise + background,
            0.0,
            1.0
        )

    # Shuffle the balanced dataset
    order = generator.permutation(len(labels))

    images = images[order]
    labels = labels[order]

    # Flatten images into neural network inputs
    inputs = images.reshape(
        -1,
        IMAGE_SIZE ** 2
    )

    return inputs, labels
