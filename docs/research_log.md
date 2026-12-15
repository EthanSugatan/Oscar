
# OSCAR Research and Development Log

Developed by Machineford Interdisciplinary
Project Initiated: 2026-12-10

---

## Entry 001 - 2026-12-10

### MATEO v0.0.1 - Visual Acquisition

**Development Branch:** feature/mateo-camera
**Status:** In Development

### Development Milestones

| Date | Milestone | Status |
|---|---|---|
| 2026-12-10 | GitHub repository initialized | Complete |
| 2026-12-10 | Apache 2.0 license established | Complete |
| 2026-12-10 | Development environment configured | Complete |
| 2026-12-10 | Camera acquisition implemented | Complete |
| 2026-12-10 | First successful live camera feed | Complete |
| 2026-12-10 | Configurable resolution implemented | Complete |
| 2026-12-10 | Performance telemetry implemented | Complete |
| 2026-12-10 | Heads-up display implemented | Complete |
| 2026-12-10 | Automated unit tests implemented | Complete |
| 2026-12-10 | All eight unit tests passed | Complete |

### Experiment 001 - Visual Acquisition

**Date:** 2026-12-10

**Objective:**
Validate real-time visual acquisition and establish
preliminary performance measurements.

**Environment:**
- Hardware: Lenovo LOQ 15
- Operating System: Windows
- Python: 3.14.7
- OpenCV: 5.1.0
- NumPy: 2.5.5

**Results:**

| Parameter | Measured Value |
|---|---|
| Resolution | 1280 x 720 |
| Frame Rate | 30.85 FPS |
| Frame Read Time | 7.96 ms |
| Frames Acquired | 79 |
| Uptime | 3.1 s |
| Pixel Throughput | 28.43 MP/s |

**Conclusion:**
MATEO successfully acquired and displayed real-time
visual information alongside performance telemetry.

**Limitations:**
- Measurements represent a single observation.
- Sustained performance has not been established.
- Frame read time does not represent total camera latency.

### Experiment 002 - Automated Software Validation

**Date:** 2026-12-10

**Objective:**
Validate camera and telemetry subsystem functionality
under simulated operating conditions.

| Test | Result |
|---|---|
| Camera initialization | PASS |
| Camera initialization failure | PASS |
| Frame acquisition | PASS |
| Frame acquisition failure | PASS |
| Camera release | PASS |
| Frame rate calculation | PASS |
| Frame statistics | PASS |
| Initial statistics | PASS |

**Results:**
- Tests Executed: 8
- Tests Passed: 8
- Tests Failed: 0
- Success Rate: 100%
- Execution Time: 0.197 seconds

**Conclusion:**
All automated tests passed. Camera and telemetry
subsystems demonstrated expected behavior under
the tested conditions.

**Limitations:**
- Camera hardware was simulated using mocking.
- Physical hardware reliability requires separate testing.

### Version Control History

| Date | Commit | Description |
|---|---|---|
| 2026-12-10 | b647475 | Initial visual acquisition system |
| 2026-12-10 | ca12d2f | Visual telemetry and performance HUD |

### Remaining Objectives

- Complete sustained hardware validation.
- Verify physical camera shutdown.
- Merge visual acquisition branch into main.
- Begin MATEO v0.0.2 development.

---


### EXP-004 - Separable Filter Optimization

**Date:** 2026-12-10
**Version:** MATEO v0.0.2

**Objective:**
Improve computational efficiency of Gaussian filtering
and Sobel edge detection without reducing image resolution.

**Method:**
- Decomposed two-dimensional kernels into separable operations.
- Introduced 16-bit integer intermediate calculations.
- Reduced unnecessary floating-point operations.
- Preserved replicated boundary padding.
- Maintained independently implemented NumPy algorithms.

**Results:**

| Algorithm | Original FPS | Optimized FPS | Improvement |
|---|---|---|---|
| Gaussian | 21.57 | 26.08 | 20.91% |
| Sobel | 14.04 | 16.59 | 18.16% |

**Resolution:** 1280 x 720

**Conclusion:**
Preliminary observations indicate improved performance
in both optimized visual processing algorithms.

**Limitations:**
- Measurements are preliminary observations.
- Algorithm execution time was not measured independently.
- Sustained performance benchmarking remains necessary.
- Automated regression testing requires confirmation.

**Future Research:**
- GPU acceleration
- Multithreaded visual processing
- Adaptive processing resolution
- Memory allocation optimization
- Comparison against OpenCV implementations


### EXP-005 - Real-Time Motion Detection

**Date:** 2026-12-10
**Version:** MATEO v0.0.2

**Objective:**
Introduce temporal visual awareness through the
comparison of consecutive image frames.

**Implementation:**
- Short-term visual memory
- Absolute frame differencing
- Intensity thresholding
- Morphological dilation
- Contour extraction
- Motion region localization
- Bounding box center calculations
- Real-time motion visualization

**Configuration:**
- Resolution: 1280 x 720
- Intensity Threshold: 25
- Minimum Contour Area: 500 px^2
- Morphological Kernel: 3 x 3
- Dilation Iterations: 2

**Results:**
Real-time motion detection was successfully
demonstrated using the integrated webcam.

**Limitations:**
- Stationary objects are not detected.
- Lighting changes may generate false detections.
- Motion regions do not have persistent identities.
- Semantic object recognition is not implemented.
- Quantitative performance validation is pending.
- Automated regression results are pending confirmation.

**Conclusion:**
MATEO demonstrated the ability to retain and compare
consecutive visual observations, establishing an
initial foundation for temporal perception.


### TEST-003 - Visual Processing and Motion Validation

**Date:** 2026-12-10
**Version:** MATEO v0.0.2

| Subsystem | Tests Passed |
|---|---|
| Camera | 5/5 |
| Telemetry | 3/3 |
| Image Processing | 10/10 |
| Motion Detection | 7/7 |

**Total Tests:** 25
**Tests Passed:** 25
**Tests Failed:** 0
**Success Rate:** 100%
**Execution Time:** 0.176 seconds

**Physical Validation:**
Real-time motion detection was successfully
demonstrated using the integrated webcam.

**Conclusion:**
All implemented subsystems passed their automated
validation procedures. Initial live testing
confirmed functionality of all five vision modes.

---

### ADR-001 - Hybrid Perception Architecture

**Date:** 2026-12-10
**Status:** Accepted

**Decision:**
MATEO will utilize a hybrid development approach
combining pretrained neural perception models with
independently developed algorithms and architecture.

**Rationale:**
- Accelerate initial development.
- Reduce neural network training requirements.
- Preserve architectural independence.
- Enable future replacement of pretrained models.
- Establish a platform for comparative research.

**Constraints:**
- External models must be documented and attributed.
- Model licensing must be evaluated.
- Perception components must remain interchangeable.
- OSCAR's core reasoning engine will be developed
  independently by Machineford.

**Future Objective:**
Research and develop independently trained perception
models as computational resources and expertise grow.


### EXP-006 - Initial Neural Perception Validation

**Date:** 2026-12-10
**Version:** MATEO v0.0.3
**Reference Model:** YOLOX-Nano

**Objective:**
Validate real-time semantic object detection and
identify limitations of the external reference model.

**Configuration:**
- Camera Resolution: 1280 x 720
- Model Input Resolution: 416 x 416
- Inference Backend: OpenCV DNN
- Inference Target: CPU
- Confidence Threshold: 0.35
- NMS Threshold: 0.45

**Performance Results:**

| Observation | FPS | Detection Time |
|---|---:|---:|
| 1 | 29.99 | 17.52 ms |
| 2 | 29.11 | 16.75 ms |
| 3 | 29.35 | 14.76 ms |

**Recognition Results:**

| Object | Classification | Result |
|---|---|---|
| Person | Apparent person detection | Correct |
| Cell Phone | Cell Phone | Correct |
| Shaker Bottle | Cup | Related Classification |
| Book | TV / Laptop / Refrigerator | Incorrect |
| Book | No Detection | Missed Detection |

**Automated Validation:**
- Tests Passed: 33/33
- Tests Failed: 0
- Execution Time: 0.290 seconds

**Identified Limitations:**
- Inconsistent classification across consecutive frames.
- Incorrect classification of visually similar objects.
- Sensitivity to object orientation requires investigation.
- No persistent object identities.
- No contextual reasoning.
- HUD may obscure object labels.
- Recognition accuracy has not been formally quantified.

**Conclusion:**
The initial neural perception pipeline successfully
demonstrated real-time object detection at approximately
30 FPS.

Recognition limitations establish research opportunities
for independently developed neural networks, object
tracking, temporal association, and contextual reasoning.

YOLOX-Nano remains a temporary reference model rather
than the intended final source of MATEO's visual intelligence.

**Future Research:**
- Independently trained neural networks.
- Classification consistency.
- Multi-angle object recognition.
- Persistent object tracking.
- Temporal confidence aggregation.
- Contextual object interpretation.

### TEST-004 - v0.0.3 Release Candidate Verification

**Date:** 2026-12-10 (America/Chicago)
**Status:** Candidate validated; release merge and tag pending authorization
**Baseline Branch:** feature/mateo-object-detection
**Baseline Commit:** df04a8b55c4ef4df824d96cca6a2a1d73665cc45

**Repository Verification:**
- Local and GitHub feature branch heads matched the baseline commit.
- GitHub and local main pointed to cd5fc09 (merged v0.0.2).
- Existing local tags were mateo-v0.0.1 and mateo-v0.0.2.
- No v0.0.3 PR existed at the initial inspection.
- The user's EXP-006 entry was the only uncommitted change in the active clone.
- The tracked model directory is `models/`; the Windows directory is `Models/`.
- `*.onnx` ignores the reference binary under both capitalizations.
- No ONNX files are tracked.

**Environment:**
- Windows; existing project virtual environment retained.
- Python 3.14.7; NumPy 2.5.5; OpenCV 5.1.0.
- Code and test changes prepared in an isolated working copy because the
  active clone is outside the session's writable area.
- Original active clone and its EXP-006 edit were left untouched.

**Automated Method and Results:**
- Before changes: 33/33 existing tests passed in 0.333 s.
- Added seven application integration tests using simulated acquisition,
  synthetic raw predictions, and mocked native window operations. Real
  processing, motion, telemetry, reference decoding, and drawing execute.
- Covered six-mode switching, lazy model loading/reuse, missing model fallback,
  load retry, camera initialization/acquisition failure, and inference failure
  with resource cleanup.
- Added three detector boundary tests for malformed output shape, clipping,
  and retention of overlapping predictions from different classes.
- After additions: 43/43 tests passed in 0.395 s; no failures.
- Command: `python -B -m unittest discover -s tests -v`.
- `git diff --check` passed after the test changes.

**Real Model Smoke Check:**
- Loaded the existing local YOLOX-Nano ONNX binary through OpenCV DNN.
- Input: synthetic black BGR uint8 frame, 1280 x 720 pixels.
- Actual network output: `(1, 3549, 85)`; all values finite.
- Postprocessing and the full `detect()` path agreed; both produced zero boxes.
- No webcam was accessed and no footage was collected.
- OpenCV emitted a warning that target selection is not supported by its
  new graph engine. Inference completed successfully. This check does not
  independently establish the graph engine's target selection behavior.

**Physical Validation (User Report):**
The user explicitly confirmed in this session that all six live camera modes
and shutdown work following the Git recovery. This is separate from the
automated checks; no new timing or recognition accuracy measurements were
provided with that confirmation.

**Review and Limitations:**
- Existing runtime implementation was preserved; changes add tests and
  documentation, including the previously uncommitted EXP-006.
- EXP-006's original content is retained as the user's historical record.
- Synthetic predictions do not establish real-world detection accuracy.
- The blank-frame smoke check validates model loading and execution only.
- Preliminary EXP-006 observations remain uncontrolled snapshots. In
  particular, the apparent person box did not expose a clearly readable label;
  it does not establish a quantified correct classification rate.
- The existing display file contains an earlier Display definition followed
  by the active v0.0.3 definition. Python binds the latter; cleanup is deferred.
- HUD label overlap and persistent object identity remain known limitations.
- No new dependency, pretrained binary, dataset, or cognitive engine was added.

**Next Action:**
Review the release candidate PR and obtain release merge authorization. After
merging, update and verify main, create `mateo-v0.0.3` on the verified merged
commit, then create a separate NumPy neural network research branch. The
specific educational network is a proposal until discussed with the user.


### EXP-007 - Independent Artificial Neuron Training

**Date:** 2026-12-10
**Project:** OSCAR / MATEO
**Branch:** research/mateo-neural-network
**Status:** Successful Initial Experiment

**Objective:**
Implement and train an artificial neuron independently
using NumPy, without pretrained weights or automatic
differentiation frameworks.

**Implementation:**
- Reproducible random parameter initialization
- Weighted summation
- Numerically stable sigmoid activation
- Binary cross-entropy loss
- Analytic gradient calculation
- Central finite-difference gradient validation tests
- Full-batch gradient descent
- Binary classification

**Training Configuration:**

| Parameter | Value |
|---|---|
| Architecture | Single sigmoid neuron |
| Input Count | 2 |
| Trainable Parameters | 3 |
| Training Dataset | AND truth table |
| Training Samples | 4 |
| Epochs | 1500 |
| Learning Rate | 0.5 |
| Random Seed | 42 |
| Numerical Precision | Float64 |
| Framework | NumPy |

**Results:**

| Metric | Value |
|---|---|
| Initial Loss | 0.6936829383 |
| Final Loss | 0.0232390914 |
| Loss Reduction | 96.65% |
| Training Accuracy | 100% |
| Correct Classifications | 4/4 |

**Learned Parameters:**
- Weight 1: 6.82896141
- Weight 2: 6.82896113
- Bias: -10.417582376746434

**Classification Results:**

| Inputs | Activation | Prediction | Target |
|---|---|---|---|
| 0, 0 | 0.000030 | 0 | 0 |
| 0, 1 | 0.026893 | 0 | 0 |
| 1, 0 | 0.026893 | 0 | 0 |
| 1, 1 | 0.962324 | 1 | 1 |

**Observations:**
- Training loss decreased throughout the recorded epochs.
- Both weights converged to approximately equal values.
- The neuron learned the AND decision boundary without
  explicitly programmed logical rules.
- All training examples were correctly classified.

**Limitations:**
- The training dataset contains only four examples.
- Generalization has not been evaluated.
- A single neuron cannot solve nonlinearly separable
  classification problems such as XOR.
- Visual recognition is not yet implemented.
- Trained parameters are not yet persisted to disk.

**Conclusion:**
Machineford successfully demonstrated an independently
implemented trainable artificial neuron using established
mathematical learning principles.

This establishes the initial mathematical foundation
for MATEO's independent neural network development.

**Next Research Objectives:**
- Dense neural network layers
- Multiple activation functions
- Multilayer forward propagation
- Backpropagation through interconnected layers
- Nonlinear classification using XOR


### EXP-008 - Independent Multilayer Neural Network

**Date:** 2026-12-10
**Project:** OSCAR / MATEO
**Branch:** research/mateo-neural-network
**Status:** Successful

**Objective:**
Develop and validate an independently implemented
multilayer neural network capable of learning
nonlinearly separable classification problems.

**Implementation:**
- Configurable dense neural layers
- Xavier-style parameter initialization
- Hyperbolic tangent activation
- Sigmoid output activation
- Multilayer forward propagation
- Binary cross-entropy loss
- Analytic multilayer backpropagation
- Full-batch gradient descent
- Central finite-difference gradient verification

**Training Configuration:**

| Parameter | Value |
|---|---|
| Dataset | XOR truth table |
| Training Samples | 4 |
| Architecture A | Single sigmoid neuron |
| Architecture B | 2-2-1 multilayer perceptron |
| Hidden Activation | Tanh |
| Output Activation | Sigmoid |
| Epochs | 5000 |
| Learning Rate | 0.5 |
| Random Seed | 42 |
| Numerical Precision | Float64 |
| Framework | NumPy |

**Comparative Results:**

| Metric | Single Neuron | Multilayer Network |
|---|---:|---:|
| Trainable Parameters | 3 | 9 |
| Final Loss | 0.69314718 | 0.00125040 |
| Training Accuracy | 50% | 100% |
| Correct Classifications | 2/4 | 4/4 |

**Multilayer Training Time:** 0.613556 seconds

**Recorded Training Loss:**

| Epoch | Single Neuron | Multilayer Network |
|---|---:|---:|
| 2500 | 0.69314718 | 0.00257108 |
| 3000 | 0.69314718 | 0.00212351 |
| 3500 | 0.69314718 | 0.00180829 |
| 4000 | 0.69314718 | 0.00157434 |
| 4500 | 0.69314718 | 0.00139385 |
| 5000 | 0.69314718 | 0.00125040 |

**Learned Network Parameters:**

Hidden Weights:
[[ 3.91531303, -3.95000944],
 [-3.78459982,  4.06094541]]

Hidden Biases:
[1.81439262, 1.90439730]

Output Weights:
[[-7.17965362],
 [-7.16214464]]

Output Bias:
[6.66102913]

**Classification Results:**

| Inputs | Activation | Prediction | Target |
|---|---:|---:|---:|
| 0, 0 | 0.000912 | 0 | 0 |
| 0, 1 | 0.998349 | 1 | 1 |
| 1, 0 | 0.998355 | 1 | 1 |
| 1, 1 | 0.000790 | 0 | 0 |

**Automated Validation:**
- Tests Passed: 59/59
- Tests Failed: 0
- Test Execution Time: 1.054 seconds
- Existing Regression Tests: 51
- New Neural Network Tests: 8
- Analytic gradient verification passed.

**Observations:**
- The single-neuron baseline converged to
  approximately neutral activation values.
- The multilayer network correctly learned all
  four XOR classifications.
- Hidden neurons developed complementary weights.
- The multilayer network achieved approximately
  554 times lower final loss than the baseline.
- All existing automated regression tests passed.

**Limitations:**
- Training was evaluated using only four examples.
- No independent generalization dataset was used.
- Only one random initialization was evaluated.
- Training time represents a single measurement.
- The architecture supports one hidden layer.
- Multiclass classification remains unimplemented.
- Visual recognition remains unimplemented.
- Learned parameters are not yet persisted to disk.

**Conclusion:**
Machineford successfully demonstrated an independently
implemented multilayer neural network capable of
learning nonlinear relationships through analytic
backpropagation and gradient descent.

The experiment establishes a mathematical foundation
for more complex independently trained neural networks.

**Next Research Objectives:**
- Configurable multilayer architectures
- ReLU activation
- Softmax activation
- Categorical cross-entropy
- Multiclass classification
- Parameter persistence
- Convolutional neural networks
- Independently trained visual classification


### EXP-009 - Independent Visual Classification

**Date:** 2026-12-10
**Project:** OSCAR / MATEO
**Branch:** research/mateo-neural-network
**Status:** Successful

**Objective:**
Develop and train an independently implemented
multiclass neural network capable of recognizing
visual patterns in previously unseen synthetic images.

**Implementation:**
- Configurable neural network depth and width
- He-style hidden layer initialization
- ReLU hidden activation
- Numerically stable softmax activation
- Categorical cross-entropy loss
- Analytic multilayer backpropagation
- Mini-batch gradient descent
- Reproducible synthetic image generation
- Independent test dataset evaluation
- Confusion matrix generation
- Model parameter saving and loading

**Training Configuration:**

| Parameter | Value |
|---|---|
| Architecture | 576-64-32-4 |
| Trainable Parameters | 39140 |
| Hidden Layers | 2 |
| Image Resolution | 24 x 24 |
| Color Channels | 1 |
| Classes | 4 |
| Training Samples | 2400 |
| Testing Samples | 600 |
| Epochs | 40 |
| Nominal Batch Size | 64 |
| Learning Rate | 0.05 |
| Model Seed | 42 |
| Training Dataset Seed | 101 |
| Testing Dataset Seed | 202 |
| Batch Shuffling Seed | 303 |
| Numerical Precision | Float64 |
| Neural Network Framework | NumPy |
| Image Generation | OpenCV |

**Experimental Results:**

| Metric | Value |
|---|---:|
| Initial Training Loss | 1.503808 |
| Final Training Loss | 0.373860 |
| Test Loss | 0.512615 |
| Training Loss Reduction | 75.14% |
| Training Accuracy | 85.83% |
| Test Accuracy | 78.50% |
| Generalization Gap | 7.33 percentage points |
| Correct Test Predictions | 471/600 |
| Incorrect Test Predictions | 129/600 |
| Random Guessing Baseline | 25.00% |
| Training Time | 1.622 seconds |

**Recorded Training Progress:**

| Epoch | Loss | Accuracy |
|---|---:|---:|
| 5 | 0.975120 | 53.75% |
| 10 | 0.824538 | 64.96% |
| 15 | 0.679075 | 70.88% |
| 20 | 0.702761 | 69.04% |
| 25 | 0.370299 | 88.96% |
| 30 | 0.380117 | 85.62% |
| 35 | 0.342280 | 83.71% |
| 40 | 0.373860 | 85.83% |

**Per-Class Test Performance:**

| Class | Correct | Total | Accuracy |
|---|---:|---:|---:|
| Circle | 132 | 150 | 88.00% |
| Square | 93 | 150 | 62.00% |
| Triangle | 134 | 150 | 89.33% |
| Cross | 112 | 150 | 74.67% |

**Confusion Matrix:**

Rows: Actual classes
Columns: Predicted classes
Class Order: Circle, Square, Triangle, Cross

[[132, 18,   0,   0],
 [  6, 93,  17,  34],
 [  0,  0, 134,  16],
 [  0, 16,  22, 112]]

**Model Persistence:**

File:
experiments/output/shape_classifier.npz

Reload Verification: PASSED

The restored model reproduced the original
test classification predictions.

**Observations:**
- The network successfully learned visual patterns
  directly from numerical pixel intensities.
- Performance exceeded the random guessing baseline
  by 53.50 percentage points.
- The network generalized to separately generated
  synthetic images.
- Squares demonstrated the lowest recognition rate.
- Triangles demonstrated the highest recognition rate.
- Training accuracy and loss fluctuated during
  later epochs.
- Model parameter persistence was successful.

**Limitations:**
- Evaluation is restricted to synthetic images.
- Only one model initialization was evaluated.
- No separate validation dataset was established.
- Preliminary development checks used the same
  test configuration.
- A fresh holdout dataset is needed for subsequent
  unbiased performance evaluation.
- Spatial relationships are not explicitly preserved
  by the dense architecture.
- Real-world webcam recognition remains untested.
- Object localization and multi-object detection
  remain unimplemented.
- Training time represents a single measurement.

**Conclusion:**
Machineford successfully developed and trained an
independently implemented visual classification
neural network without pretrained weights or
automatic differentiation frameworks.

The model achieved 78.50% accuracy on separately
generated synthetic test images, establishing an
initial baseline for future visual intelligence
research.

**Next Research Objectives:**
- Live webcam classification
- Convolutional neural network development
- Independently implemented convolution
- Pooling and spatial feature extraction
- Improved dataset diversity
- Fresh holdout evaluation
- Object localization
- Multi-object detection

EXP-010 - Live Independent Neural Vision and Physical Validation
Experiment date: 2026-12-10 (Central Time; observations also discussed on 2026-12-11 UTC)
Recovery and review date: 2026-12-15
Project: OSCAR / MATEO
Branch: research/mateo-neural-network
Committed baseline: b51330d866bc3cbef64e2b867c11d611b84c2c82
Status: Live integration demonstrated; physical recognition unsuccessful; local automated regression suite passed. Recovered source changes were uncommitted at review time.

Objective:
Integrate Machineford's independently trained dense shape classifier with the live webcam pipeline, preserve the existing six camera modes, and perform preliminary physical validation of the synthetic-image classifier.

Implementation:
- main.py: adds mode 7 (NEURAL), lazy model initialization and reuse, model-load error handling, and neural observation rendering while retaining modes 1–6 and camera/window cleanup.
- mateo/neural_vision.py: implements centered region extraction, grayscale conversion, polarity adjustment, contrast normalization, preliminary invalid-input rejection, independent NumPy classification, confidence-based abstention, timing and visualization of the model's input and scores.
- tests/test_neural_vision.py: six unit tests and one application integration test covering ROI dimensions, blank rejection, polarity invariance, confident classification, preservation of the input frame during rendering, uncertain classification, incompatible model dimensions, mode switching, model reuse and camera release. Test fixtures use a simulated classifier; no webcam or trained weight file is required.
Configuration:
Parameter	Value
Model	MF-SHAPE-001 (EXP-009 dense classifier)
Training architecture	576–64–32–4
Trainable parameters	39,140 (EXP-009 architecture)
Class order	Circle, Square, Triangle, Cross
Model artifact	experiments/output/shape_classifier.npz
Region of interest	Centered square; side length floor(0.55 × min(frame height, frame width)), at least 1 pixel
Grayscale	OpenCV BGR-to-grayscale; float64 for preprocessing
Background estimate	Median of the ROI border pixels
Contrast estimate	Greater of background minus 5th percentile and 95th percentile minus background
Minimum contrast	35.0 grayscale intensity units; lower values rejected
Polarity	Select dark or light foreground according to greater contrast
Normalization	Foreground divided by estimated contrast, clipped to [0, 1]
Resize	24 × 24 with OpenCV INTER_AREA
Foreground occupancy	Fraction of resized pixels greater than 0.35
Valid occupancy interval	[0.04, 0.65], inclusive
Accepted class	Highest softmax score >= 0.70; otherwise UNCERTAIN
Invalid region	NO VALID SHAPE; no classifier inference
Timing	ROI extraction, preprocessing, inference if applicable, and observation assembly; excludes camera acquisition and rendering


Reported physical observations (2026-12-10):
Input	Output	Interpretation
Circle	Triangle, 95%	Incorrect
Square	Triangle, approximately 70%	Incorrect
Triangle	UNCERTAIN	Abstention
Cross	UNCERTAIN	Abstention
Blank paper	NO VALID SHAPE	Appropriate rejection
Human head	Circle, 99.4%	False acceptance
Unspecified random object	Triangle, 85.49%	False acceptance


- Observed loop throughput: 30.79 FPS.
- Observed neural processing time: 3.91 ms (single reported observation, not a repeated benchmark or end-to-end latency).
- Correct classifications of the four intended physical shapes: 0/4, including two abstentions.
- Rejections of the three listed non-shape inputs: 1/3.
- These counts describe only the reported convenience sample; no population accuracy or statistically reliable rejection rate is established. The scores are not calibrated probabilities of correctness. YOLOX book and bottle observations belong to the separate reference detector evaluation, not MF-SHAPE-001.
Recovery and regression verification (2026-12-15):
- User's Lenovo Windows PowerShell repository was on research/mateo-neural-network, at b51330d, matching the locally recorded remote-tracking head.
- git status showed modified main.py and untracked mateo/neural_vision.py and tests/test_neural_vision.py.
- git diff --stat showed 83 insertions and 13 deletions in tracked main.py; untracked files were not included in that diff.
- Command: .\.venv\Scripts\python.exe -m unittest discover -s tests -v.
- User-provided terminal evidence: 76 tests ran in 1.202 s, result OK. No failures reported. This is the Windows local run, not a new independent or Linux execution.
- The model artifact was present (301,187 bytes; displayed last write time 2026-12-10 10:20 PM). SHA-256 and exact correspondence to the original physical trial remain to be confirmed.
- The research log ended at EXP-009 before this entry.
- Static review of the three recovered files on 2026-12-15 verified the implementation details above and all three parsed successfully as Python source. No runtime or webcam test was performed during the archive review.
Limitations and review findings:
- The fixed central ROI is an observation guide, not learned localization or full-frame detection.
- The classifier has four closed-set outputs, without a learned unknown/background category. Contrast/occupancy rejection and the 0.70 softmax threshold do not reliably reject out-of-distribution inputs, as the physical results demonstrate.
- Potential causes of the synthetic-to-real gap include differences in lighting, perspective, outlines versus filled shapes, backgrounds, preprocessing and spatial representation. The experiment does not isolate which cause dominates.
- Model loading checks input/output dimensions but does not authenticate class order, training provenance or the precise weight artifact.
- The seven new tests validate implementation behavior with synthetic frames and simulated model responses, not the actual trained model's physical accuracy. Additional coverage should include actual model loading, corrupt/missing artifact handling, the large-frame rendering path, threshold boundary cases, and controlled physical evaluation.
- Linux regression tests and live modes 1–7 / q remain to be checked during NIMO migration. The current archive review does not certify a production release.
Conclusion:
The engineering objective of integrating an independently trained model into live perception was demonstrated. The physical recognition objective was unsuccessful for the reported examples. This negative result is retained as a baseline for further research, not evidence of scientific novelty or reliable object recognition.

Next research objectives (proposed):
- Preserve the recovered source and exact trained artifact; record its checksum and verify the Linux environment without overwriting the Windows baseline.
- Reproduce MF-SHAPE-001 under controlled conditions; examine the intermediate model input, rejection logic and domain gap.
- Investigate independent convolution, pooling and spatial feature extraction in EXP-011 / proposed MF-SHAPE-002, with mathematical and finite-difference verification.
- Establish distinct training, validation and fresh holdout data; include appropriate real-world and unknown examples, and compare dense and convolutional baselines under matched conditions. Evaluate classification, rejection and computational cost separately. Exact CNN architecture and acceptance criteria remain open decisions.