
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Purpose:
Display visual information and real-time
performance telemetry.
"""

import cv2


class Display:

    def __init__(self):

        # Establish display properties
        self._window_name = "MATEO - Visual Acquisition"
        self._font = cv2.FONT_HERSHEY_SIMPLEX
        self._color = (100, 255, 150)
        self._font_scale = 0.5
        self._thickness = 1

    def show_frame(self, frame, statistics):

        # Copy the frame to preserve the original image
        display_frame = frame.copy()

        # Create the telemetry panel
        cv2.rectangle(
            display_frame,
            (10, 10),
            (290, 190),
            (15, 25, 20),
            -1
        )

        # Organize telemetry information
        information = [
            "M.A.T.E.O.",
            "STATUS: ONLINE",
            f"FPS: {statistics['fps']:.2f}",
            f"RES: {statistics['width']} x {statistics['height']}",
            f"READ TIME: {statistics['acquisition_ms']:.2f} ms",
            f"FRAMES: {statistics['frame_count']}",
            f"UPTIME: {statistics['uptime']:.1f} s"
        ]

        # Establish initial text position
        x_position = 20
        y_position = 30

        # Display each telemetry measurement
        for line in information:

            cv2.putText(
                display_frame,
                line,
                (x_position, y_position),
                self._font,
                self._font_scale,
                self._color,
                self._thickness
            )

            y_position += 24

        # Display the completed frame
        cv2.imshow(self._window_name, display_frame)

    def close(self):

        # Close all display windows
        cv2.destroyAllWindows()
