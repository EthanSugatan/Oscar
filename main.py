
"""
Project OSCAR
Machineford Interdisciplinary

Purpose:
Primary program entry point and initial
MATEO visual acquisition demonstration.
"""

import cv2
from mateo.camera import Camera


def main():

    camera = None

    try:

        # Initialize MATEO
        camera = Camera()
        running = True

        print("[MATEO] Camera initialized.")
        print("[MATEO] Press Q to terminate.")

        while running:

            # Acquire visual information
            frame = camera.read_frame()

            # Display visual information
            cv2.imshow("MATEO - Visual Acquisition", frame)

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
        cv2.destroyAllWindows()

        print("[MATEO] Visual acquisition terminated.")


if __name__ == "__main__":
    main()

