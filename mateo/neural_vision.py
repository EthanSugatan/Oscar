
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Independent Neural Vision
Model: MF-SHAPE-001
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Integrate independently trained neural networks
with MATEO's real-time visual perception system.

Capabilities:
- Region of interest extraction
- Grayscale image preprocessing
- Automatic foreground polarity adjustment
- Contrast normalization
- Preliminary invalid input rejection
- Independent neural network inference
- Classification score reporting
- Performance measurement
- Neural input visualization
"""

import cv2
import time
import numpy as np

from pathlib import Path
from mateo.neural.classifier import Classifier


class NeuralVision:

    CLASS_NAMES = (
        "Circle",
        "Square",
        "Triangle",
        "Cross"
    )

    IMAGE_SIZE = 24

    def __init__(
        self,
        model_path=None,
        confidence_threshold=0.70
    ):

        # Validate the classification threshold
        if not 0.0 <= confidence_threshold <= 1.0:

            raise ValueError(
                "Invalid classification threshold."
            )

        self.confidence_threshold = confidence_threshold

        # Establish the trained model location
        if model_path is None:

            model_path = (
                Path(__file__).resolve().parent.parent
                / "experiments"
                / "output"
                / "shape_classifier.npz"
            )

        # Load Machineford's independently trained parameters
        self.model = Classifier.load(model_path)

        # Verify model compatibility
        if (
            self.model.layer_sizes[0]
            != self.IMAGE_SIZE ** 2
            or self.model.layer_sizes[-1]
            != len(self.CLASS_NAMES)
        ):

            raise ValueError(
                "Incompatible neural vision model."
            )

        self.model_name = "MF-SHAPE-001"

        # Establish display properties
        self._font = cv2.FONT_HERSHEY_SIMPLEX
        self._color = (208, 227, 118)

    def get_region(self, frame):

        # Retrieve frame dimensions
        height, width = frame.shape[:2]

        # Establish a centered square observation region
        size = max(1, int(min(height, width) * 0.55))

        x = (width - size) // 2
        y = (height - size) // 2

        region = frame[
            y:y + size,
            x:x + size
        ]

        bounds = {
            "x": x,
            "y": y,
            "size": size
        }

        return region, bounds

    def preprocess(self, region):

        # Convert the observation region to grayscale
        if region.ndim == 3:

            gray = cv2.cvtColor(
                region,
                cv2.COLOR_BGR2GRAY
            )

        else:

            gray = region.copy()

        gray = gray.astype(np.float64)

        # Estimate background intensity from the image border
        border = np.concatenate((
            gray[0, :],
            gray[-1, :],
            gray[:, 0],
            gray[:, -1]
        ))

        background = np.median(border)

        # Estimate foreground contrast in both polarities
        dark_contrast = (
            background - np.percentile(gray, 5)
        )

        light_contrast = (
            np.percentile(gray, 95) - background
        )

        contrast = max(
            dark_contrast,
            light_contrast
        )

        # Reject images with insufficient contrast
        if contrast < 35.0:

            preview = np.zeros(
                (self.IMAGE_SIZE, self.IMAGE_SIZE),
                dtype=np.float64
            )

            return None, preview

        # Convert dark shapes into light foreground objects
        if dark_contrast > light_contrast:

            foreground = background - gray

        else:

            foreground = gray - background

        # Normalize foreground intensities
        normalized = np.clip(
            foreground / contrast,
            0.0,
            1.0
        )

        # Resize to the trained model's input dimensions
        preview = cv2.resize(
            normalized,
            (self.IMAGE_SIZE, self.IMAGE_SIZE),
            interpolation=cv2.INTER_AREA
        )

        # Estimate the fraction of foreground pixels
        occupancy = np.mean(preview > 0.35)

        # Reject nearly empty or excessively filled regions
        if occupancy < 0.04 or occupancy > 0.65:

            return None, preview

        # Flatten the image into 576 numerical inputs
        inputs = preview.reshape(1, -1)

        return inputs, preview

    def classify(self, frame):

        # Record perception start time
        start_time = time.perf_counter()

        # Extract the central observation region
        region, bounds = self.get_region(frame)

        # Prepare the image for neural inference
        inputs, preview = self.preprocess(region)

        # Establish the default observation
        observation = {
            "label": "NO VALID SHAPE",
            "candidate": None,
            "class_id": None,
            "confidence": None,
            "probabilities": None,
            "bounds": bounds,
            "preview": preview
        }

        # Execute our neural network on valid input
        if inputs is not None:

            probabilities = self.model.forward(
                inputs
            )[0]

            class_id = int(
                np.argmax(probabilities)
            )

            confidence = float(
                probabilities[class_id]
            )

            candidate = self.CLASS_NAMES[class_id]

            observation["candidate"] = candidate
            observation["confidence"] = confidence

            observation["probabilities"] = (
                probabilities.copy()
            )

            # Retain classifications above the threshold
            if confidence >= self.confidence_threshold:

                observation["label"] = candidate
                observation["class_id"] = class_id

            else:

                observation["label"] = "UNCERTAIN"

        # Measure total preprocessing and inference time
        observation["inference_ms"] = (
            time.perf_counter() - start_time
        ) * 1000.0

        return observation

    def render(self, frame, observation):

        # Preserve the original camera frame
        display_frame = frame.copy()

        height, width = frame.shape[:2]

        bounds = observation["bounds"]

        x = bounds["x"]
        y = bounds["y"]
        size = bounds["size"]

        # Select the observation display color
        if observation["class_id"] is None:

            color = (0, 190, 255)

        else:

            color = self._color

        # Draw the central observation guide
        cv2.rectangle(
            display_frame,
            (x, y),
            (x + size - 1, y + size - 1),
            color,
            2
        )

        # Construct the classification label
        label = observation["label"].upper()

        if observation["confidence"] is not None:

            label += (
                f" | {observation['confidence']:.1%}"
            )

        # Display the model classification
        cv2.putText(
            display_frame,
            label,
            (x, min(height - 10, y + size + 25)),
            self._font,
            0.65,
            color,
            2
        )

        # Display additional telemetry on full-sized frames
        if width >= 900 and height >= 400:

            panel_x = width - 275

            cv2.rectangle(
                display_frame,
                (panel_x, 10),
                (width - 10, 185),
                (15, 25, 20),
                -1
            )

            information = [
                self.model_name,
                "BACKEND: NUMPY",
                "PRETRAINED: NO",
                f"PARAMETERS: {self.model.parameter_count()}",
                f"NEURAL TIME: {observation['inference_ms']:.2f} ms",
                "INPUT: 24 x 24",
                f"STATUS: {observation['label'].upper()}"
            ]

            for index, line in enumerate(information):

                cv2.putText(
                    display_frame,
                    line,
                    (panel_x + 10, 30 + index * 23),
                    self._font,
                    0.45,
                    self._color,
                    1
                )

            # Convert the neural input into a visible preview
            preview = (
                observation["preview"] * 255
            ).astype(np.uint8)

            preview = cv2.resize(
                preview,
                (120, 120),
                interpolation=cv2.INTER_NEAREST
            )

            preview = cv2.cvtColor(
                preview,
                cv2.COLOR_GRAY2BGR
            )

            preview_x = width - 140
            preview_y = height - 155

            # Display the actual neural network input
            display_frame[
                preview_y:preview_y + 120,
                preview_x:preview_x + 120
            ] = preview

            cv2.putText(
                display_frame,
                "MODEL INPUT",
                (preview_x, preview_y + 140),
                self._font,
                0.45,
                self._color,
                1
            )

            # Display the complete classification distribution
            probabilities = observation["probabilities"]

            if probabilities is not None:

                for index, name in enumerate(self.CLASS_NAMES):

                    probability = probabilities[index]

                    cv2.putText(
                        display_frame,
                        f"{name.upper()}: {probability:.1%}",
                        (20, height - 95 + index * 23),
                        self._font,
                        0.55,
                        self._color,
                        1
                    )

        return display_frame
