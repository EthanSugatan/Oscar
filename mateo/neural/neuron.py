
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Artificial Neuron
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Implement an independently trainable artificial
neuron using NumPy and mathematical operations.

Capabilities:
- Parameter initialization
- Forward propagation
- Sigmoid activation
- Binary cross-entropy loss
- Analytic gradient calculation
- Gradient descent
- Binary classification

No pretrained weights or automatic differentiation
frameworks are used.
"""

import numpy as np


class Neuron:

    def __init__(self, input_count, seed=42):

        # Validate the number of inputs
        if input_count < 1:
            raise ValueError(
                "Input count must be positive."
            )

        self.input_count = input_count

        # Initialize a reproducible random generator
        generator = np.random.default_rng(seed)

        # Initialize trainable weights
        self.weights = generator.normal(
            loc=0.0,
            scale=0.1,
            size=input_count
        )

        # Initialize the trainable bias
        self.bias = 0.0

    def sigmoid(self, z):

        # Calculate a numerically stable sigmoid
        activation = np.exp(
            -np.logaddexp(0.0, -z)
        )

        return activation

    def _validate_inputs(self, inputs):

        # Convert input data to a numerical array
        inputs = np.asarray(
            inputs,
            dtype=np.float64
        )

        # Verify input dimensions
        if (
            inputs.ndim != 2
            or inputs.shape[1] != self.input_count
            or inputs.shape[0] == 0
        ):

            raise ValueError(
                "Invalid input dimensions."
            )

        return inputs

    def _validate_targets(self, targets, sample_count):

        # Convert expected outputs to a numerical array
        targets = np.asarray(
            targets,
            dtype=np.float64
        )

        # Verify target dimensions
        if targets.shape != (sample_count,):

            raise ValueError(
                "Invalid target dimensions."
            )

        # Verify binary classification targets
        if not np.all(
            (targets == 0) | (targets == 1)
        ):

            raise ValueError(
                "Targets must be zero or one."
            )

        return targets

    def weighted_sum(self, inputs):

        inputs = self._validate_inputs(inputs)

        # Calculate the weighted sum and bias
        z = inputs @ self.weights + self.bias

        return z

    def forward(self, inputs):

        # Calculate the weighted input
        z = self.weighted_sum(inputs)

        # Apply the activation function
        predictions = self.sigmoid(z)

        return predictions

    def loss(self, inputs, targets):

        # Calculate weighted inputs
        z = self.weighted_sum(inputs)

        targets = self._validate_targets(
            targets,
            len(z)
        )

        # Calculate stable binary cross-entropy
        losses = np.logaddexp(
            0.0,
            (1.0 - 2.0 * targets) * z
        )

        # Calculate the mean loss
        mean_loss = np.mean(losses)

        return float(mean_loss)

    def backward(self, inputs, targets):

        inputs = self._validate_inputs(inputs)

        targets = self._validate_targets(
            targets,
            len(inputs)
        )

        # Perform forward propagation
        predictions = self.forward(inputs)

        # Calculate prediction errors
        errors = predictions - targets

        # Calculate the weight gradients
        weight_gradients = (
            inputs.T @ errors
        ) / len(inputs)

        # Calculate the bias gradient
        bias_gradient = np.mean(errors)

        return weight_gradients, float(bias_gradient)

    def train_step(self, inputs, targets, learning_rate=0.1):

        # Validate the learning rate
        if (
            not np.isfinite(learning_rate)
            or learning_rate <= 0
        ):

            raise ValueError(
                "Learning rate must be positive and finite."
            )

        # Calculate parameter gradients
        weight_gradients, bias_gradient = self.backward(
            inputs,
            targets
        )

        # Update the trainable weights
        self.weights -= learning_rate * weight_gradients

        # Update the trainable bias
        self.bias -= learning_rate * bias_gradient

        # Calculate loss after the parameter update
        current_loss = self.loss(inputs, targets)

        return current_loss

    def predict(self, inputs):

        # Calculate activation outputs
        predictions = self.forward(inputs)

        # Convert outputs into binary classifications
        classifications = (
            predictions >= 0.5
        ).astype(np.int64)

        return classifications
