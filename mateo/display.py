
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

"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Visual Display
Version: 0.0.3
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Display visual information, performance telemetry,
motion regions, and neural object detections.
"""

import cv2


class Display:

    def __init__(self):

        # Establish display properties
        self._window_name = "MATEO - Visual Perception"
        self._font = cv2.FONT_HERSHEY_SIMPLEX
        self._color = (100, 255, 150)
        self._font_scale = 0.5
        self._thickness = 1

        # Establish object detection display properties
        self._object_color = (255, 210, 80)

    def _draw_region(self, frame, region, label, color):

        # Retrieve bounding box information
        x = region["x"]
        y = region["y"]
        width = region["width"]
        height = region["height"]

        center_x = region["center_x"]
        center_y = region["center_y"]

        # Draw the bounding box
        cv2.rectangle(
            frame,
            (x, y),
            (x + width - 1, y + height - 1),
            color,
            2
        )

        # Draw the bounding box center
        cv2.circle(
            frame,
            (center_x, center_y),
            4,
            color,
            -1
        )

        # Display the region label
        cv2.putText(
            frame,
            label,
            (x, max(15, y - 8)),
            self._font,
            self._font_scale,
            color,
            self._thickness
        )

    def show_frame(
        self,
        frame,
        statistics,
        mode_name="RAW",
        motion_regions=None,
        detections=None,
        detection_time=None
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

                self._draw_region(
                    display_frame,
                    region,
                    f"MOTION {index + 1}",
                    self._color
                )

        # Display detected objects
        if detections is not None:

            for detection in detections:

                # Construct the object label
                label = (
                    f"{detection['label'].upper()} "
                    f"{detection['confidence']:.0%}"
                )

                self._draw_region(
                    display_frame,
                    detection,
                    label,
                    self._object_color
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

        # Add neural perception telemetry
        if detections is not None:

            information.append("MODEL: YOLOX-NANO")

            information.append(
                f"OBJECTS: {len(detections)}"
            )

        # Display total object detection execution time
        if detection_time is not None:

            information.append(
                f"DETECT TIME: {detection_time * 1000:.2f} ms"
            )

        # Calculate the required telemetry panel height
        panel_height = 22 + 24 * len(information)

        # Create the telemetry panel
        cv2.rectangle(
            display_frame,
            (10, 10),
            (310, panel_height),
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
