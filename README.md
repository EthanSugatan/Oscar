# Oscar
Open-Source Cognitive Architecture for Reasoning (OSCAR). It is a general-purpose artificial intelligence and cognitive architecture developed by Machineford Interdisciplinary.

**Last Updated:** 2026-12-10

**Current implementation:** MATEO v0.0.3 release candidate

OSCAR is the planned reasoning, memory, and planning architecture. MATEO is
its perception and interaction subsystem. The current prototype implements
visual acquisition, processing, motion detection, and reference object detection.
OSCAR's cognitive engine has not yet been implemented.

## Run the prototype

From the repository root in Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

If `.venv` already exists, use it directly. The environment verified on
2026-12-10 uses Python 3.14.7, NumPy 2.5.5, and OpenCV 5.1.0
(`opencv-python` 5.1.0.95). These are observed versions; dependencies in
`requirements.txt` are currently unpinned.

Focus the camera window to use these controls:

| Key | Mode |
|---|---|
| `1` | Raw camera frame |
| `2` | NumPy grayscale |
| `3` | Separable Gaussian filtering |
| `4` | Sobel gradients |
| `5` | Frame-difference motion detection |
| `6` | Temporary YOLOX-Nano object detector |
| `q` | Quit and release camera resources |

Modes 1-5 run without model weights. Mode 6 loads the model on first use;
if loading fails, the current mode remains available and loading can be retried.

## Reference model

Obtain `yolox_nano.onnx` using the source and download links in
[models/README.md](models/README.md), and place it at
`models/yolox_nano.onnx`. The tracked directory is lowercase `models/`.
Model binaries are ignored and must not be committed. Weight redistribution
rights remain unresolved.

YOLOX is a temporary integration reference and comparative baseline.
Machineford's objective is to design and train its own perception model,
beginning with mathematical fundamentals implemented in NumPy. OSCAR's
core reasoning will also be independently developed.

## Validate

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The v0.0.3 candidate has 43 automated tests. Camera input, network output,
and native window operations are simulated in the application integration
tests; real preprocessing, decoding, image processing, telemetry, and drawing
code execute. Tests require no webcam or ONNX binary. These checks do not
measure real-world detection accuracy.

The user separately confirmed all six live modes and shutdown on 2026-12-10.
See [the research log](docs/research_log.md) for evidence and limitations,
[the architecture](docs/architecture.md) for module boundaries, and
[model provenance and research objectives](models/README.md) for the
independent model development plan.

## Release procedure

Review the candidate, obtain release merge authorization, and merge its PR.
Then update `main` with `git pull --ff-only origin main`, rerun the complete
suite, verify the merged commit and live behavior, and create the release tag
on that verified commit. Create the neural network research branch from
verified `main`. An open PR does not constitute a merged release.
