
"""
Project OSCAR
Machineford Interdisciplinary

Version: MATEO 0.0.2 - Development
Last Updated: 2026-12-10

Purpose:
Coordinate visual acquisition, processing,
performance telemetry, and display systems.
"""

import cv2
import time

from mateo.camera import Camera
from mateo.telemetry import Telemetry
from mateo.display import Display
from mateo.processing import ImageProcessor


def main():

    camera = None
    display = Display()

    # Define available visual processing modes
    modes = {
        1: "RAW",
        2: "GRAYSCALE",
        3: "GAUSSIAN",
        4: "SOBEL"
    }

    current_mode = 1

    try:

        # Initialize MATEO's visual subsystems
        camera = Camera()
        telemetry = Telemetry()
        processor = ImageProcessor()

        running = True

        print("[MATEO] Camera initialized.")
        print("[MATEO] Telemetry initialized.")
        print("[MATEO] Image processor initialized.")
        print("[MATEO] Display initialized.")

        print("\n[MATEO] Vision controls:")
        print("1 - Raw vision")
        print("2 - Grayscale")
        print("3 - Gaussian filtering")
        print("4 - Sobel edge detection")
        print("Q - Terminate\n")

        while running:

            # Record acquisition start time
            start_time = time.perf_counter()

            # Acquire visual information
            frame = camera.read_frame()

            # Calculate frame acquisition time
            acquisition_time = (
                time.perf_counter() - start_time
            )

            # Apply the selected processing algorithm
            processed_frame = processor.process(
                frame,
                current_mode
            )

            # Update performance telemetry
            telemetry.update(frame, acquisition_time)
            statistics = telemetry.get_statistics()

            # Display processed visual information
            display.show_frame(
                processed_frame,
                statistics,
                modes[current_mode]
            )

            # Retrieve keyboard input
            key = cv2.waitKey(1) & 0xFF

            # Change the visual processing mode
            if key == ord("1"):
                current_mode = 1

            elif key == ord("2"):
                current_mode = 2

            elif key == ord("3"):
                current_mode = 3

            elif key == ord("4"):
                current_mode = 4

            elif key == ord("q"):
                running = False

    except RuntimeError as error:

        print("[MATEO] Error:", error)

    finally:

        # Release camera hardware
        if camera is not None:
            camera.release()

        # Close display windows
        display.close()

        print("[MATEO] Visual acquisition terminated.")


if __name__ == "__main__":
    main()
