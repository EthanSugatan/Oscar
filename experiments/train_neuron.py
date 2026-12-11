
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Experiment: Initial Artificial Neuron Training
Date Created: 2026-12-10

Purpose:
Demonstrate reproducible training of an independent
artificial neuron using a binary AND classification
problem.
"""

import numpy as np

from mateo.neural.neuron import Neuron


def main():

    # Establish the training inputs
    inputs = np.array([
        [0.0, 0.0],
        [0.0, 1.0],
        [1.0, 0.0],
        [1.0, 1.0]
    ])

    # Establish the expected outputs
    targets = np.array([0, 0, 0, 1])

    # Establish training parameters
    epochs = 1500
    learning_rate = 0.5
    seed = 42

    # Initialize the artificial neuron
    neuron = Neuron(2, seed=seed)

    print("\n======================================")
    print(" MACHINEFORD NEURAL NETWORK RESEARCH")
    print(" MATEO - ARTIFICIAL NEURON")
    print(" Date: 2026-12-10")
    print("======================================")

    print("\nINITIAL PARAMETERS")
    print("Weights:", neuron.weights)
    print("Bias:", neuron.bias)
    print("Initial loss:", neuron.loss(inputs, targets))

    print("\nTRAINING")

    # Train the artificial neuron
    for epoch in range(epochs):

        loss = neuron.train_step(
            inputs,
            targets,
            learning_rate
        )

        # Display periodic training results
        if (epoch + 1) % 100 == 0:

            print(
                f"Epoch {epoch + 1:4d} / {epochs}"
                f" | Loss: {loss:.6f}"
            )

    # Generate final predictions
    probabilities = neuron.forward(inputs)
    predictions = neuron.predict(inputs)

    # Calculate training classification accuracy
    accuracy = np.mean(predictions == targets)

    print("\nFINAL PARAMETERS")
    print("Weights:", neuron.weights)
    print("Bias:", neuron.bias)

    print("\nCLASSIFICATION RESULTS")
    print("Input       Output     Prediction   Target")

    for index in range(len(inputs)):

        print(
            f"{inputs[index]}    "
            f"{probabilities[index]:.6f}   "
            f"{predictions[index]}            "
            f"{targets[index]}"
        )

    print(f"\nTraining accuracy: {accuracy:.2%}")
    print("Final loss:", neuron.loss(inputs, targets))

    print("\n[MATEO] Training complete.")


if __name__ == "__main__":
    main()
