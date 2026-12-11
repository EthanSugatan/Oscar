
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Object Detection
Version: 0.0.3
Date Created: 2026-12-10

Purpose:
Perform neural object detection and generate
structured environmental observations.

Model:
YOLOX-Nano, developed by Megvii.
https://github.com/Megvii-BaseDetection/YOLOX
"""

import cv2
import numpy as np

from pathlib import Path


class ObjectDetector:

    def __init__(
        self,
        model_path=None,
        confidence_threshold=0.35,
        nms_threshold=0.45
    ):

        # Establish detection parameters
        self._input_size = 416
        self._confidence_threshold = confidence_threshold
        self._nms_threshold = nms_threshold

        # Establish the default model location
        if model_path is None:
            model_path = (
                Path(__file__).resolve().parent.parent
                / "models"
                / "yolox_nano.onnx"
            )

        # Load the pretrained neural network
        self._network = cv2.dnn.readNetFromONNX(
            str(model_path)
        )

        # Configure local CPU inference
        self._network.setPreferableBackend(
            cv2.dnn.DNN_BACKEND_OPENCV
        )

        self._network.setPreferableTarget(
            cv2.dnn.DNN_TARGET_CPU
        )

        # Define the COCO object categories
        self._classes = [
            "person", "bicycle", "car", "motorcycle",
            "airplane", "bus", "train", "truck",
            "boat", "traffic light", "fire hydrant",
            "stop sign", "parking meter", "bench",
            "bird", "cat", "dog", "horse", "sheep",
            "cow", "elephant", "bear", "zebra",
            "giraffe", "backpack", "umbrella",
            "handbag", "tie", "suitcase", "frisbee",
            "skis", "snowboard", "sports ball",
            "kite", "baseball bat", "baseball glove",
            "skateboard", "surfboard", "tennis racket",
            "bottle", "wine glass", "cup", "fork",
            "knife", "spoon", "bowl", "banana",
            "apple", "sandwich", "orange", "broccoli",
            "carrot", "hot dog", "pizza", "donut",
            "cake", "chair", "couch", "potted plant",
            "bed", "dining table", "toilet", "tv",
            "laptop", "mouse", "remote", "keyboard",
            "cell phone", "microwave", "oven",
            "toaster", "sink", "refrigerator", "book",
            "clock", "vase", "scissors",
            "teddy bear", "hair drier", "toothbrush"
        ]

        # Generate the model's prediction grids
        self._grid, self._strides = self._create_grid()

    def _create_grid(self):

        grids = []
        strides = []

        # Generate prediction coordinates at each scale
        for stride in (8, 16, 32):

            size = self._input_size // stride

            x_coordinates, y_coordinates = np.meshgrid(
                np.arange(size),
                np.arange(size)
            )

            grid = np.column_stack((
                x_coordinates.ravel(),
                y_coordinates.ravel()
            ))

            grids.append(grid)

            strides.append(
                np.full((size * size, 1), stride)
            )

        # Combine the individual prediction grids
        grid = np.concatenate(grids).astype(np.float32)

        expanded_strides = np.concatenate(
            strides
        ).astype(np.float32)

        return grid, expanded_strides

    def preprocess(self, frame):

        # Retrieve the original image dimensions
        height, width = frame.shape[:2]

        # Calculate the resizing scale
        scale = min(
            self._input_size / width,
            self._input_size / height
        )

        resized_width = int(width * scale)
        resized_height = int(height * scale)

        # Resize without distorting the aspect ratio
        resized = cv2.resize(
            frame,
            (resized_width, resized_height)
        )

        # Establish the padded model input
        padded = np.full(
            (self._input_size, self._input_size, 3),
            114,
            dtype=np.uint8
        )

        padded[
            :resized_height,
            :resized_width
        ] = resized

        # Convert the image to neural network input format
        blob = cv2.dnn.blobFromImage(
            padded,
            scalefactor=1.0,
            size=(self._input_size, self._input_size),
            swapRB=False,
            crop=False
        )

        return blob, scale

    def postprocess(self, output, scale, frame_shape):

        # Retrieve original image dimensions
        height, width = frame_shape[:2]

        # Validate the expected prediction format
        expected_shape = (1, len(self._grid), 85)

        if output.shape != expected_shape:
            raise RuntimeError(
                f"Unexpected model output: {output.shape}"
            )

        predictions = output[0].copy()

        # Calculate combined object and class confidence
        scores = (
            predictions[:, 4:5]
            * predictions[:, 5:]
        )

        class_ids = np.argmax(scores, axis=1)
        confidence = np.max(scores, axis=1)

        # Identify predictions above the confidence threshold
        valid_indices = np.flatnonzero(
            confidence > self._confidence_threshold
        )

        boxes = []
        confidences = []
        categories = []

        # Decode valid object predictions
        for index in valid_indices:

            prediction = predictions[index]
            stride = self._strides[index, 0]

            # Calculate bounding box center
            center = (
                prediction[:2] + self._grid[index]
            ) * stride

            # Calculate bounding box dimensions
            dimensions = np.exp(
                prediction[2:4]
            ) * stride

            # Convert to corner coordinates
            minimum = (
                center - dimensions / 2
            ) / scale

            maximum = (
                center + dimensions / 2
            ) / scale

            # Restrict coordinates to the original image
            x1 = int(round(np.clip(minimum[0], 0, width)))
            y1 = int(round(np.clip(minimum[1], 0, height)))

            x2 = int(round(np.clip(maximum[0], 0, width)))
            y2 = int(round(np.clip(maximum[1], 0, height)))

            # Retain valid bounding boxes
            if x2 > x1 and y2 > y1:

                boxes.append([
                    x1,
                    y1,
                    x2 - x1,
                    y2 - y1
                ])

                confidences.append(
                    float(confidence[index])
                )

                categories.append(
                    int(class_ids[index])
                )

        detections = []

        # Suppress overlapping predictions within each class
        if len(boxes) > 0:

            retained = cv2.dnn.NMSBoxesBatched(
                boxes,
                confidences,
                categories,
                self._confidence_threshold,
                self._nms_threshold
            )

            retained = np.asarray(retained).flatten()

            # Generate structured object observations
            for index in retained:

                index = int(index)

                x, y, box_width, box_height = boxes[index]

                detection = {
                    "class_id": categories[index],
                    "label": self._classes[categories[index]],
                    "confidence": confidences[index],
                    "x": x,
                    "y": y,
                    "width": box_width,
                    "height": box_height,
                    "center_x": x + box_width // 2,
                    "center_y": y + box_height // 2
                }

                detections.append(detection)

        return detections

    def detect(self, frame):

        # Prepare the image for neural inference
        blob, scale = self.preprocess(frame)

        # Execute the neural network
        self._network.setInput(blob)
        output = self._network.forward()

        # Interpret the neural network predictions
        detections = self.postprocess(
            output,
            scale,
            frame.shape
        )

        return detections
