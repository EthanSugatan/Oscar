
"""
Project OSCAR
Machineford Interdisciplinary

Version: MATEO 0.0.3 - Development
Last Updated: 2026-12-10

Purpose:
Coordinate visual acquisition, image processing,
motion detection, neural object detection,
performance telemetry, and display systems.
"""

import cv2
import time

from mateo.camera import Camera
from mateo.telemetry import Telemetry
from mateo.display import Display
from mateo.processing import ImageProcessor
from mateo.motion import MotionDetector
from mateo.detection import ObjectDetector


def main():

    camera = None
    object_detector = None
    display = Display()

    # Define available visual processing modes
    modes = {
        1: "RAW",
        2: "GRAYSCALE",
        3: "GAUSSIAN",
        4: "SOBEL",
        5: "MOTION",
        6: "OBJECTS"
    }

    current_mode = 1

    try:

        # Initialize MATEO's visual subsystems
        camera = Camera()
        telemetry = Telemetry()
        processor = ImageProcessor()
        motion_detector = MotionDetector()

        running = True

        print("[MATEO] Camera initialized.")
        print("[MATEO] Telemetry initialized.")
        print("[MATEO] Image processor initialized.")
        print("[MATEO] Motion detector initialized.")
        print("[MATEO] Display initialized.")

        print("\n[MATEO] Vision controls:")
        print("1 - Raw vision")
        print("2 - Grayscale")
        print("3 - Gaussian filtering")
        print("4 - Sobel edge detection")
        print("5 - Motion detection")
        print("6 - Object detection")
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

            # Initialize perception information
            motion_regions = None
            detections = None
            detection_time = None

            # Execute motion detection
            if current_mode == 5:

                gray_frame = processor.grayscale(frame)

                motion_regions = motion_detector.detect(
                    gray_frame
                )

                processed_frame = frame

            # Execute neural object detection
            elif current_mode == 6:

                detection_start = time.perf_counter()

                detections = object_detector.detect(frame)

                detection_time = (
                    time.perf_counter() - detection_start
                )

                processed_frame = frame

            else:

                # Execute classical image processing
                processed_frame = processor.process(
                    frame,
                    current_mode
                )

            # Update performance telemetry
            telemetry.update(frame, acquisition_time)
            statistics = telemetry.get_statistics()

            # Display visual information
            display.show_frame(
                processed_frame,
                statistics,
                modes[current_mode],
                motion_regions,
                detections,
                detection_time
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

            elif key == ord("5"):

                # Clear outdated visual memory
                if current_mode != 5:
                    motion_detector.reset()

                current_mode = 5

            elif key == ord("6"):

                # Load the neural network only when required
                if object_detector is None:

                    print("[MATEO] Loading YOLOX-Nano...")

                    try:

                        object_detector = ObjectDetector()

                        print("[MATEO] Object detector initialized.")

                    except (cv2.error, RuntimeError, OSError) as error:

                        print("[MATEO] Model loading failed:", error)

                # Activate object detection if available
                if object_detector is not None:
                    current_mode = 6

            elif key == ord("q"):
                running = False

    except (RuntimeError, cv2.error) as error:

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
