
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Experiment: EXP-008
Component: Nonlinear Neural Network Training
Date Created: 2026-12-10

Purpose:
Compare single-neuron and multilayer neural network
performance on a nonlinearly separable XOR dataset.
"""

import numpy as np
import time

from mateo.neural.neuron import Neuron
from mateo.neural.network import NeuralNetwork


def train_model(
    model,
    name,
    inputs,
    targets,
    epochs,
    learning_rate
):

    print("\n--------------------------------------")
    print(name)
    print("--------------------------------------")

    # Record the initial loss
    initial_loss = model.loss(inputs, targets)

    print(f"Initial loss: {initial_loss:.8f}")

    # Record training start time
    start_time = time.perf_counter()

    # Execute model training
    for epoch in range(epochs):

        loss = model.train_step(
            inputs,
            targets,
            learning_rate
        )

        # Display periodic training measurements
        if (epoch + 1) % 500 == 0:

            print(
                f"Epoch {epoch + 1:5d} / {epochs}"
                f" | Loss: {loss:.8f}"
            )

    # Calculate total training time
    training_time = (
        time.perf_counter() - start_time
    )

    # Generate final classification results
    activations = model.forward(inputs)
    predictions = model.predict(inputs)

    # Calculate training accuracy
    accuracy = np.mean(
        predictions == targets
    )

    # Calculate final loss
    final_loss = model.loss(inputs, targets)

    # Display classification results
    print("\nCLASSIFICATION RESULTS")
    print("Input       Activation   Prediction   Target")

    for index in range(len(inputs)):

        print(
            f"{inputs[index]}    "
            f"{activations[index]:.6f}     "
            f"{predictions[index]}            "
            f"{targets[index]}"
        )

    print(f"\nFinal loss: {final_loss:.8f}")
    print(f"Training accuracy: {accuracy:.2%}")
    print(f"Training time: {training_time:.6f} s")

    results = {
        "initial_loss": initial_loss,
        "final_loss": final_loss,
        "accuracy": accuracy,
        "training_time": training_time
    }

    return results


def main():

    # Establish the XOR dataset
    inputs = np.array([
        [0.0, 0.0],
        [0.0, 1.0],
        [1.0, 0.0],
        [1.0, 1.0]
    ])

    targets = np.array([0, 1, 1, 0])

    # Establish shared training parameters
    epochs = 5000
    learning_rate = 0.5
    seed = 42

    print("\n======================================")
    print(" MACHINEFORD NEURAL NETWORK RESEARCH")
    print(" MATEO - NONLINEAR CLASSIFICATION")
    print(" EXP-008")
    print(" Date: 2026-12-10")
    print("======================================")

    print("\nTRAINING CONFIGURATION")
    print("Dataset: XOR")
    print("Training samples:", len(inputs))
    print("Epochs:", epochs)
    print("Learning rate:", learning_rate)
    print("Random seed:", seed)

    # Initialize the single-neuron baseline
    neuron = Neuron(
        input_count=2,
        seed=seed
    )

    # Initialize the multilayer network
    network = NeuralNetwork(
        input_count=2,
        hidden_count=2,
        seed=seed
    )

    # Train the single-neuron baseline
    baseline = train_model(
        neuron,
        "MODEL A - SINGLE NEURON",
        inputs,
        targets,
        epochs,
        learning_rate
    )

    # Train the multilayer network
    multilayer = train_model(
        network,
        "MODEL B - MULTILAYER NETWORK",
        inputs,
        targets,
        epochs,
        learning_rate
    )

    # Display the learned network parameters
    print("\nLEARNED NETWORK PARAMETERS")

    print("\nHidden weights:")
    print(network.hidden.weights)

    print("\nHidden biases:")
    print(network.hidden.bias)

    print("\nOutput weights:")
    print(network.output.weights)

    print("\nOutput bias:")
    print(network.output.bias)

    # Display the comparative research results
    print("\n======================================")
    print(" COMPARATIVE RESULTS")
    print("======================================")

    print("\nSingle neuron:")
    print("Trainable parameters: 3")
    print(f"Final loss: {baseline['final_loss']:.8f}")
    print(f"Accuracy: {baseline['accuracy']:.2%}")

    print("\nMultilayer network:")
    print("Trainable parameters: 9")
    print(f"Final loss: {multilayer['final_loss']:.8f}")
    print(f"Accuracy: {multilayer['accuracy']:.2%}")

    print("\n[MATEO] Experiment complete.")


if __name__ == "__main__":
    main()
