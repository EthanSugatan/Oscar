
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Purpose:
Initialize the camera, acquire visual information,
and manage camera hardware resources.
"""

import cv2


class Camera:

    def __init__(self, camera_index=0, width=1280, height=720):

        # Initialize the camera
        self._camera_index = camera_index
        self._capture = cv2.VideoCapture(camera_index)

        # Verify successful initialization
        if not self._capture.isOpened():
            self._capture.release()
            raise RuntimeError("Unable to initialize camera.")

        # Request camera resolution
        self._capture.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self._capture.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    def read_frame(self):

        # Acquire an individual frame
        success, frame = self._capture.read()

        # Verify successful frame acquisition
        if not success:
            raise RuntimeError("Unable to acquire frame.")

        return frame

    def release(self):

        # Release camera hardware
        self._capture.release()
