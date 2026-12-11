
**Project:** OSCAR
**Organization:** Machineford Interdisciplinary
**Document Version:** 0.0.3
**Date Created:** 2026-12-10
**Last Updated:** 2026-12-10
**Status:** In Development

## Scope and independence

OSCAR (Open-Source Cognitive Architecture for Reasoning) is the user-facing
cognitive architecture. MATEO (Multimodal Assistant for Task Execution and
Observation) is its perception and interaction subsystem.

The current runtime is a visual perception prototype. OSCAR's reasoning,
persistent memory, planning, audio perception, and task execution are planned
and have not been implemented or validated. The `oscar/` package is a placeholder.

OSCAR's fundamental reasoning must be independently developed. Temporary
pretrained perception models do not determine the cognitive architecture.
Machineford intends to design and train its own perception networks using
numerical frameworks as computational tools. Established algorithms will be
attributed without claims of original invention.

## Implemented visual pipeline

`main.py` coordinates acquisition, the selected processing mode, telemetry,
and rendering. A frame is processed in one mode at a time.

| Module | Current responsibility |
|---|---|
| `mateo/camera.py` | Request camera resolution, acquire BGR uint8 frames, release hardware |
| `mateo/processing.py` | Independent NumPy grayscale, cross-correlation, separable Gaussian and Sobel algorithms |
| `mateo/motion.py` | Previous-frame memory, differencing, thresholding, dilation, contour regions, reset on entry |
| `mateo/detection.py` | Temporary YOLOX-Nano adapter: preprocessing, local ONNX inference, decoding, class-aware NMS |
| `mateo/telemetry.py` | Rolling FPS, acquisition call duration, dimensions, frame count, uptime |
| `mateo/display.py` | Draw processing output, motion/object regions, labels, and HUD on a copied frame |

The detector is loaded lazily when key `6` is selected. A failed load retains
the previous mode. The same detector instance is reused on later visits.
Normal quit and handled camera/inference failures release the camera and
close display windows in the application's `finally` block.

## Reference detection interface

`ObjectDetector.detect(frame)` returns a list of dictionaries:

| Fields | Meaning |
|---|---|
| `class_id`, `label` | Reference model category and human-readable label |
| `confidence` | Objectness multiplied by class score; not a calibrated probability |
| `x`, `y`, `width`, `height` | Bounding box in original image pixels |
| `center_x`, `center_y` | Integer bounding box center in original image pixels |

The current adapter expects raw output of shape `(1, 3549, 85)` from the
416 x 416 reference model. It preserves the BGR channel order, pads with
intensity 114, decodes strides 8/16/32, clips boxes to image boundaries, and
uses confidence 0.35 and NMS 0.45 by default. The model binary stays local.

The dictionary interface is a compatibility target for future custom
detectors. It is not yet a formal subsystem protocol. Tracking identities,
temporal uncertainty, calibrated confidence, and 3D position are not provided.

## Next research milestone (proposed implementation)

Begin with a small NumPy network whose forward and backward passes can be
checked mathematically: seeded random initialization, dense layers,
activations, loss, analytic gradients, finite-difference checks, and gradient
descent on a synthetic problem. Discuss the specific teaching architecture
before treating it as a settled design. This research must be isolated from
the working camera application and must not depend on YOLOX weights or an
external LLM service.

Later stages are an independently designed image classifier, then full-image
localization and detection, followed by controlled comparisons and integration.
Training frameworks, datasets, detector topology, and replacement timing are
not yet selected. XOR convergence alone would establish a mathematical sanity
check, not visual recognition or generalization.

## Revision History

| Version | Date | Description |
|---|---|---|
| 0.0.1 | 2026-12-10 | Initial system architecture and MATEO visual acquisition subsystem |
| 0.0.3 | 2026-12-10 | Documented verified visual pipeline, reference detection interface, independence constraints, and proposed NumPy milestone |

---

