
"""
Project OSCAR
Machineford Interdisciplinary

Purpose:
Coordinate MATEO's visual acquisition,
performance telemetry, and display systems.
"""

import cv2
import time

from mateo.camera import Camera
from mateo.telemetry import Telemetry
from mateo.display import Display


def main():

    camera = None
    display = Display()

    try:

        # Initialize MATEO's visual subsystems
        camera = Camera()
        telemetry = Telemetry()

        running = True

        print("[MATEO] Camera initialized.")
        print("[MATEO] Telemetry initialized.")
        print("[MATEO] Display initialized.")
        print("[MATEO] Press Q to terminate.")

        while running:

            # Record acquisition start time
            start_time = time.perf_counter()

            # Acquire visual information
            frame = camera.read_frame()

            # Calculate frame acquisition time
            acquisition_time = (
                time.perf_counter() - start_time
            )

            # Update performance telemetry
            telemetry.update(frame, acquisition_time)
            statistics = telemetry.get_statistics()

            # Display visual information and telemetry
            display.show_frame(frame, statistics)

            # Check for termination input
            if (cv2.waitKey(1) & 0xFF) == ord("q"):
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
