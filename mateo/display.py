
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Visual Display
Version: 0.0.2
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Display raw and processed visual information,
performance telemetry, and detected motion regions.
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

    def show_frame(
        self,
        frame,
        statistics,
        mode_name="RAW",
        motion_regions=None
    ):

        # Convert grayscale images for colored HUD rendering
        if frame.ndim == 2:

            display_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_GRAY2BGR
            )

        else:

            # Preserve original visual information
            display_frame = frame.copy()

        # Display detected motion regions
        if motion_regions is not None:

            for index, region in enumerate(motion_regions):

                x = region["x"]
                y = region["y"]
                width = region["width"]
                height = region["height"]

                center_x = region["center_x"]
                center_y = region["center_y"]

                # Draw the motion bounding box
                cv2.rectangle(
                    display_frame,
                    (x, y),
                    (x + width - 1, y + height - 1),
                    self._color,
                    2
                )

                # Draw the bounding box center
                cv2.circle(
                    display_frame,
                    (center_x, center_y),
                    4,
                    self._color,
                    -1
                )

                # Label the detected region
                cv2.putText(
                    display_frame,
                    f"MOTION {index + 1}",
                    (x, max(15, y - 8)),
                    self._font,
                    self._font_scale,
                    self._color,
                    self._thickness
                )

        # Organize telemetry information
        information = [
            "M.A.T.E.O.",
            "STATUS: ONLINE",
            f"MODE: {mode_name}",
            f"FPS: {statistics['fps']:.2f}",
            f"RES: {statistics['width']} x {statistics['height']}",
            f"READ TIME: {statistics['acquisition_ms']:.2f} ms",
            f"FRAMES: {statistics['frame_count']}",
            f"UPTIME: {statistics['uptime']:.1f} s"
        ]

        # Add motion detection telemetry
        if motion_regions is not None:

            information.append(
                f"MOTION REGIONS: {len(motion_regions)}"
            )

        # Calculate the required telemetry panel height
        panel_height = 22 + 24 * len(information)

        # Create the telemetry panel
        cv2.rectangle(
            display_frame,
            (10, 10),
            (290, panel_height),
            (15, 25, 20),
            -1
        )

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
        cv2.imshow(
            self._window_name,
            display_frame
        )

    def close(self):

        # Close all display windows
        cv2.destroyAllWindows()
