
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Experiment: EXP-009
Component: Independent Visual Classification
Date Created: 2026-12-10

Purpose:
Train an independently implemented neural network
to classify synthetic visual objects and evaluate
performance on unseen images.
"""

import time
import numpy as np

from pathlib import Path
from mateo.neural.classifier import Classifier
from experiments.shapes import (
    generate_dataset,
    CLASS_NAMES
)


def main():

    # Establish experimental configuration
    architecture = (576, 64, 32, 4)

    epochs = 40
    batch_size = 64
    learning_rate = 0.05

    print("\n======================================")
    print(" MACHINEFORD NEURAL NETWORK RESEARCH")
    print(" MATEO - VISUAL CLASSIFICATION")
    print(" EXP-009")
    print(" Date: 2026-12-10")
    print("======================================")

    # Generate independent training and testing data
    print("\nGenerating synthetic datasets...")

    train_inputs, train_targets = generate_dataset(
        600,
        seed=101
    )

    test_inputs, test_targets = generate_dataset(
        150,
        seed=202
    )

    # Initialize the neural network
    model = Classifier(
        architecture,
        seed=42
    )

    # Initialize the batch shuffling generator
    generator = np.random.default_rng(303)

    print("\nTRAINING CONFIGURATION")
    print("Architecture:", architecture)
    print("Parameters:", model.parameter_count())
    print("Training samples:", len(train_inputs))
    print("Testing samples:", len(test_inputs))
    print("Classes:", CLASS_NAMES)
    print("Epochs:", epochs)
    print("Batch size:", batch_size)
    print("Learning rate:", learning_rate)

    initial_loss = model.loss(
        train_inputs,
        train_targets
    )

    print(f"\nInitial loss: {initial_loss:.6f}")

    print("\nTRAINING")

    start_time = time.perf_counter()

    # Train the neural network
    for epoch in range(epochs):

        # Randomize the sample order
        order = generator.permutation(
            len(train_inputs)
        )

        # Divide samples into mini-batches
        batch_count = int(
            np.ceil(len(order) / batch_size)
        )

        batches = np.array_split(
            order,
            batch_count
        )

        # Update parameters using each mini-batch
        for indices in batches:

            model.train_step(
                train_inputs[indices],
                train_targets[indices],
                learning_rate
            )

        # Evaluate training progress
        if (epoch + 1) % 5 == 0:

            loss = model.loss(
                train_inputs,
                train_targets
            )

            accuracy = model.accuracy(
                train_inputs,
                train_targets
            )

            print(
                f"Epoch {epoch + 1:3d}/{epochs}"
                f" | Loss: {loss:.6f}"
                f" | Accuracy: {accuracy:.2%}"
            )

    training_time = (
        time.perf_counter() - start_time
    )

    # Evaluate final training performance
    training_accuracy = model.accuracy(
        train_inputs,
        train_targets
    )

    # Evaluate the previously unseen test dataset
    test_accuracy = model.accuracy(
        test_inputs,
        test_targets
    )

    test_predictions = model.predict(
        test_inputs
    )

    # Construct the confusion matrix
    confusion = np.zeros(
        (len(CLASS_NAMES), len(CLASS_NAMES)),
        dtype=np.int64
    )

    for actual, predicted in zip(
        test_targets,
        test_predictions
    ):

        confusion[actual, predicted] += 1

    print("\n======================================")
    print(" FINAL EXPERIMENTAL RESULTS")
    print("======================================")

    print(f"Initial loss: {initial_loss:.6f}")

    print(
        f"Final training loss: "
        f"{model.loss(train_inputs, train_targets):.6f}"
    )

    print(
        f"Test loss: "
        f"{model.loss(test_inputs, test_targets):.6f}"
    )

    print(f"Training accuracy: {training_accuracy:.2%}")
    print(f"Test accuracy: {test_accuracy:.2%}")
    print(f"Training time: {training_time:.3f} s")

    print("\nPER-CLASS TEST ACCURACY")

    for index, name in enumerate(CLASS_NAMES):

        accuracy = (
            confusion[index, index]
            / confusion[index].sum()
        )

        print(f"{name:10s}: {accuracy:.2%}")

    print("\nCONFUSION MATRIX")
    print("Rows: Actual classes")
    print("Columns: Predicted classes")
    print("Class order:", CLASS_NAMES)
    print(confusion)

    # Establish the model output directory
    output_directory = (
        Path(__file__).resolve().parent
        / "output"
    )

    output_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    model_path = (
        output_directory
        / "shape_classifier.npz"
    )

    # Save independently trained parameters
    model.save(model_path)

    # Verify that the saved model reproduces predictions
    restored = Classifier.load(model_path)

    np.testing.assert_array_equal(
        model.predict(test_inputs),
        restored.predict(test_inputs)
    )

    print("\nMODEL PERSISTENCE")
    print("Saved model:", model_path)
    print("Reload verification: PASSED")

    print("\n[MATEO] Visual training complete.")


if __name__ == "__main__":
    main()
