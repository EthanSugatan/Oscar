
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Multilayer Neural Network
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Implement dense neural layers and a multilayer
perceptron using independent mathematical
operations and NumPy.

Capabilities:
- Dense neural layers
- Xavier-style parameter initialization
- Hyperbolic tangent activation
- Sigmoid activation
- Multilayer forward propagation
- Binary cross-entropy loss
- Analytic backpropagation
- Full-batch gradient descent
- Nonlinear binary classification
"""

import numpy as np


class DenseLayer:

    def __init__(self, input_count, output_count, generator):

        # Validate layer dimensions
        if input_count < 1 or output_count < 1:

            raise ValueError(
                "Layer dimensions must be positive."
            )

        # Store layer dimensions
        self.input_count = input_count
        self.output_count = output_count

        # Calculate the initialization standard deviation
        scale = np.sqrt(
            2.0 / (input_count + output_count)
        )

        # Initialize the weight matrix
        self.weights = generator.normal(
            loc=0.0,
            scale=scale,
            size=(input_count, output_count)
        )

        # Initialize the bias vector
        self.bias = np.zeros(
            output_count,
            dtype=np.float64
        )

    def forward(self, inputs):

        # Calculate the layer's weighted inputs
        output = inputs @ self.weights + self.bias

        return output

    def backward(self, inputs, output_gradient):

        # Calculate the weight gradients
        weight_gradient = (
            inputs.T @ output_gradient
        )

        # Calculate the bias gradients
        bias_gradient = np.sum(
            output_gradient,
            axis=0
        )

        # Calculate gradients with respect to layer inputs
        input_gradient = (
            output_gradient @ self.weights.T
        )

        return (
            input_gradient,
            weight_gradient,
            bias_gradient
        )

    def update(
        self,
        weight_gradient,
        bias_gradient,
        learning_rate
    ):

        # Update the layer's weights
        self.weights -= (
            learning_rate * weight_gradient
        )

        # Update the layer's biases
        self.bias -= (
            learning_rate * bias_gradient
        )


class NeuralNetwork:

    def __init__(
        self,
        input_count,
        hidden_count=2,
        seed=42
    ):

        # Establish network dimensions
        self.input_count = input_count
        self.hidden_count = hidden_count

        # Initialize a reproducible random generator
        generator = np.random.default_rng(seed)

        # Establish the hidden neural layer
        self.hidden = DenseLayer(
            input_count,
            hidden_count,
            generator
        )

        # Establish the output neural layer
        self.output = DenseLayer(
            hidden_count,
            1,
            generator
        )

    def sigmoid(self, z):

        # Calculate a numerically stable sigmoid
        activation = np.exp(
            -np.logaddexp(0.0, -z)
        )

        return activation

    def _validate_inputs(self, inputs):

        # Convert inputs to floating-point values
        inputs = np.asarray(
            inputs,
            dtype=np.float64
        )

        # Validate input dimensions
        if (
            inputs.ndim != 2
            or inputs.shape[1] != self.input_count
            or inputs.shape[0] == 0
        ):

            raise ValueError(
                "Invalid input dimensions."
            )

        # Reject invalid numerical inputs
        if not np.all(np.isfinite(inputs)):

            raise ValueError(
                "Inputs must be finite."
            )

        return inputs

    def _validate_targets(self, targets, sample_count):

        # Convert targets to floating-point values
        targets = np.asarray(
            targets,
            dtype=np.float64
        )

        # Validate the target dimensions
        if targets.shape != (sample_count,):

            raise ValueError(
                "Invalid target dimensions."
            )

        # Validate binary target values
        if not np.all(
            (targets == 0) | (targets == 1)
        ):

            raise ValueError(
                "Targets must be zero or one."
            )

        # Convert targets to a column vector
        targets = targets.reshape(-1, 1)

        return targets

    def _forward(self, inputs):

        # Calculate hidden layer weighted inputs
        hidden_z = self.hidden.forward(inputs)

        # Apply the hidden activation function
        hidden_activation = np.tanh(hidden_z)

        # Calculate output layer weighted inputs
        output_z = self.output.forward(
            hidden_activation
        )

        # Apply the output activation function
        prediction = self.sigmoid(output_z)

        return hidden_activation, output_z, prediction

    def forward(self, inputs):

        inputs = self._validate_inputs(inputs)

        # Execute multilayer forward propagation
        hidden_activation, output_z, prediction = (
            self._forward(inputs)
        )

        # Return one activation per sample
        return prediction.ravel()

    def loss(self, inputs, targets):

        inputs = self._validate_inputs(inputs)

        targets = self._validate_targets(
            targets,
            len(inputs)
        )

        # Execute multilayer forward propagation
        hidden_activation, output_z, prediction = (
            self._forward(inputs)
        )

        # Calculate numerically stable binary cross-entropy
        losses = np.logaddexp(
            0.0,
            (1.0 - 2.0 * targets) * output_z
        )

        # Calculate the mean training loss
        mean_loss = np.mean(losses)

        return float(mean_loss)

    def backward(self, inputs, targets):

        inputs = self._validate_inputs(inputs)

        targets = self._validate_targets(
            targets,
            len(inputs)
        )

        # Execute forward propagation
        hidden_activation, output_z, prediction = (
            self._forward(inputs)
        )

        # Calculate the output layer error gradient
        output_gradient = (
            prediction - targets
        ) / len(inputs)

        # Backpropagate through the output layer
        (
            hidden_gradient,
            output_weight_gradient,
            output_bias_gradient
        ) = self.output.backward(
            hidden_activation,
            output_gradient
        )

        # Apply the derivative of hyperbolic tangent
        hidden_z_gradient = (
            hidden_gradient
            * (1.0 - hidden_activation ** 2)
        )

        # Backpropagate through the hidden layer
        (
            input_gradient,
            hidden_weight_gradient,
            hidden_bias_gradient
        ) = self.hidden.backward(
            inputs,
            hidden_z_gradient
        )

        # Organize the parameter gradients
        gradients = {
            "hidden_weights": hidden_weight_gradient,
            "hidden_bias": hidden_bias_gradient,
            "output_weights": output_weight_gradient,
            "output_bias": output_bias_gradient
        }

        return gradients

    def train_step(
        self,
        inputs,
        targets,
        learning_rate=0.1
    ):

        # Validate the learning rate
        if (
            not np.isfinite(learning_rate)
            or learning_rate <= 0
        ):

            raise ValueError(
                "Learning rate must be positive and finite."
            )

        # Calculate all gradients before updating parameters
        gradients = self.backward(inputs, targets)

        # Update the hidden layer parameters
        self.hidden.update(
            gradients["hidden_weights"],
            gradients["hidden_bias"],
            learning_rate
        )

        # Update the output layer parameters
        self.output.update(
            gradients["output_weights"],
            gradients["output_bias"],
            learning_rate
        )

        # Calculate loss after the parameter update
        current_loss = self.loss(inputs, targets)

        return current_loss

    def predict(self, inputs):

        # Calculate neural network activations
        predictions = self.forward(inputs)

        # Convert activations into binary classifications
        classifications = (
            predictions >= 0.5
        ).astype(np.int64)

        return classifications
