
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Multiclass Neural Network
Date Created: 2026-12-10
Last Updated: 2026-12-10

Purpose:
Implement configurable multilayer neural networks
for independent multiclass classification.

Capabilities:
- Configurable network depth and width
- He-style parameter initialization
- ReLU hidden activation
- Softmax output activation
- Categorical cross-entropy
- Analytic backpropagation
- Mini-batch gradient descent
- Model parameter persistence

Dependencies:
NumPy only.
"""

import numpy as np


class Classifier:

    def __init__(self, layer_sizes, seed=42):

        # Validate the network architecture
        if len(layer_sizes) < 2:

            raise ValueError(
                "At least two layers are required."
            )

        if any(
            not isinstance(size, (int, np.integer))
            or size < 1
            for size in layer_sizes
        ):

            raise ValueError(
                "Layer sizes must be positive integers."
            )

        if layer_sizes[-1] < 2:

            raise ValueError(
                "At least two output classes are required."
            )

        self.layer_sizes = tuple(layer_sizes)

        # Initialize the random generator
        generator = np.random.default_rng(seed)

        self.weights = []
        self.biases = []

        # Initialize every trainable layer
        for index in range(len(layer_sizes) - 1):

            input_count = layer_sizes[index]
            output_count = layer_sizes[index + 1]

            # Use He initialization for hidden layers
            if index < len(layer_sizes) - 2:

                scale = np.sqrt(2.0 / input_count)

            else:

                scale = np.sqrt(1.0 / input_count)

            self.weights.append(
                generator.normal(
                    0.0,
                    scale,
                    (input_count, output_count)
                )
            )

            self.biases.append(
                np.zeros(
                    output_count,
                    dtype=np.float64
                )
            )

    def relu(self, values):

        # Apply rectified linear activation
        return np.maximum(values, 0.0)

    def softmax(self, values):

        # Prevent overflow during exponentiation
        shifted = values - np.max(
            values,
            axis=1,
            keepdims=True
        )

        exponentials = np.exp(shifted)

        # Normalize each prediction
        probabilities = exponentials / np.sum(
            exponentials,
            axis=1,
            keepdims=True
        )

        return probabilities

    def _validate_inputs(self, inputs):

        inputs = np.asarray(
            inputs,
            dtype=np.float64
        )

        if (
            inputs.ndim != 2
            or inputs.shape[0] == 0
            or inputs.shape[1] != self.layer_sizes[0]
        ):

            raise ValueError(
                "Invalid input dimensions."
            )

        if not np.all(np.isfinite(inputs)):

            raise ValueError(
                "Inputs must be finite."
            )

        return inputs

    def _validate_targets(self, targets, sample_count):

        targets = np.asarray(targets)

        if (
            targets.shape != (sample_count,)
            or targets.dtype.kind not in "iu"
        ):

            raise ValueError(
                "Targets must be integer class indices."
            )

        if np.any(
            (targets < 0)
            | (targets >= self.layer_sizes[-1])
        ):

            raise ValueError(
                "Target class is outside the valid range."
            )

        return targets

    def _forward(self, inputs):

        activations = [inputs]
        weighted_inputs = []

        # Propagate information through every layer
        for index in range(len(self.weights)):

            z = (
                activations[-1] @ self.weights[index]
                + self.biases[index]
            )

            weighted_inputs.append(z)

            # Apply ReLU to hidden layers
            if index < len(self.weights) - 1:

                activation = self.relu(z)

            # Apply softmax to the output layer
            else:

                activation = self.softmax(z)

            activations.append(activation)

        return activations, weighted_inputs

    def forward(self, inputs):

        inputs = self._validate_inputs(inputs)

        activations, weighted_inputs = (
            self._forward(inputs)
        )

        return activations[-1]

    def loss(self, inputs, targets):

        inputs = self._validate_inputs(inputs)

        targets = self._validate_targets(
            targets,
            len(inputs)
        )

        activations, weighted_inputs = (
            self._forward(inputs)
        )

        # Retrieve output logits
        logits = weighted_inputs[-1]

        # Calculate numerically stable log-softmax
        shifted = logits - np.max(
            logits,
            axis=1,
            keepdims=True
        )

        log_probabilities = shifted - np.log(
            np.sum(
                np.exp(shifted),
                axis=1,
                keepdims=True
            )
        )

        # Calculate categorical cross-entropy
        losses = -log_probabilities[
            np.arange(len(targets)),
            targets
        ]

        return float(np.mean(losses))

    def backward(self, inputs, targets):

        inputs = self._validate_inputs(inputs)

        targets = self._validate_targets(
            targets,
            len(inputs)
        )

        activations, weighted_inputs = (
            self._forward(inputs)
        )

        # Calculate the output error gradient
        gradient = activations[-1].copy()

        gradient[
            np.arange(len(targets)),
            targets
        ] -= 1.0

        gradient /= len(inputs)

        weight_gradients = [
            None
        ] * len(self.weights)

        bias_gradients = [
            None
        ] * len(self.biases)

        # Propagate gradients backward through the network
        for index in reversed(range(len(self.weights))):

            weight_gradients[index] = (
                activations[index].T @ gradient
            )

            bias_gradients[index] = np.sum(
                gradient,
                axis=0
            )

            # Propagate through the preceding hidden layer
            if index > 0:

                gradient = (
                    gradient @ self.weights[index].T
                )

                # Apply the derivative of ReLU
                gradient *= (
                    weighted_inputs[index - 1] > 0
                )

        return weight_gradients, bias_gradients

    def train_step(
        self,
        inputs,
        targets,
        learning_rate=0.05
    ):

        # Validate the learning rate
        if (
            not np.isfinite(learning_rate)
            or learning_rate <= 0
        ):

            raise ValueError(
                "Learning rate must be positive and finite."
            )

        # Calculate all parameter gradients
        weight_gradients, bias_gradients = (
            self.backward(inputs, targets)
        )

        # Update every trainable layer
        for index in range(len(self.weights)):

            self.weights[index] -= (
                learning_rate * weight_gradients[index]
            )

            self.biases[index] -= (
                learning_rate * bias_gradients[index]
            )

    def predict(self, inputs):

        probabilities = self.forward(inputs)

        # Select the highest-scoring class
        return np.argmax(
            probabilities,
            axis=1
        )

    def accuracy(self, inputs, targets):

        predictions = self.predict(inputs)

        targets = self._validate_targets(
            targets,
            len(predictions)
        )

        return float(
            np.mean(predictions == targets)
        )

    def parameter_count(self):

        count = 0

        # Count all trainable parameters
        for weights, biases in zip(
            self.weights,
            self.biases
        ):

            count += weights.size + biases.size

        return count

    def save(self, file_path):

        # Establish model architecture metadata
        parameters = {
            "format_version": np.array(1),
            "layer_sizes": np.array(self.layer_sizes)
        }

        # Collect all trained parameters
        for index in range(len(self.weights)):

            parameters[f"weights_{index}"] = (
                self.weights[index]
            )

            parameters[f"biases_{index}"] = (
                self.biases[index]
            )

        # Save model parameters without pickling
        np.savez_compressed(
            file_path,
            **parameters
        )

    @classmethod
    def load(cls, file_path):

        # Load the saved numerical parameters
        with np.load(
            file_path,
            allow_pickle=False
        ) as parameters:

            if parameters["format_version"].item() != 1:

                raise ValueError(
                    "Unsupported model format."
                )

            layer_sizes = tuple(
                parameters["layer_sizes"].tolist()
            )

            model = cls(layer_sizes)

            # Restore every trainable layer
            for index in range(len(model.weights)):

                weights = parameters[
                    f"weights_{index}"
                ]

                biases = parameters[
                    f"biases_{index}"
                ]

                # Validate saved parameter dimensions
                if (
                    weights.shape
                    != model.weights[index].shape
                    or biases.shape
                    != model.biases[index].shape
                ):

                    raise ValueError(
                        "Invalid saved parameter dimensions."
                    )

                if (
                    not np.all(np.isfinite(weights))
                    or not np.all(np.isfinite(biases))
                ):

                    raise ValueError(
                        "Invalid saved parameter values."
                    )

                model.weights[index] = (
                    weights.astype(np.float64)
                )

                model.biases[index] = (
                    biases.astype(np.float64)
                )

        return model
