
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Artificial Neuron Testing
Date Created: 2026-12-10

Purpose:
Validate mathematical correctness, numerical
stability, gradient calculations, reproducibility,
and artificial neuron training.
"""

import unittest
import numpy as np

from mateo.neural.neuron import Neuron


class TestNeuron(unittest.TestCase):

    def setUp(self):

        # Initialize a two-input artificial neuron
        self.neuron = Neuron(2)

        # Establish known mathematical parameters
        self.neuron.weights = np.array(
            [0.2, -0.3],
            dtype=np.float64
        )

        self.neuron.bias = 0.1

        # Establish input data and expected output
        self.inputs = np.array([[1.0, 0.0]])
        self.targets = np.array([1.0])

    def test_reproducible_initialization(self):

        first = Neuron(3, seed=42)
        second = Neuron(3, seed=42)

        np.testing.assert_array_equal(
            first.weights,
            second.weights
        )

        self.assertEqual(first.bias, second.bias)

    def test_forward_propagation(self):

        prediction = self.neuron.forward(
            self.inputs
        )

        self.assertAlmostEqual(
            prediction[0],
            0.5744425168,
            places=8
        )

    def test_binary_cross_entropy(self):

        loss = self.neuron.loss(
            self.inputs,
            self.targets
        )

        self.assertAlmostEqual(
            loss,
            0.5543552445,
            places=8
        )

    def test_numerical_stability(self):

        # Test extreme activation inputs
        values = np.array(
            [-1000.0, 0.0, 1000.0]
        )

        with np.errstate(over="raise", invalid="raise"):

            predictions = self.neuron.sigmoid(values)

            self.neuron.weights[:] = 1000.0

            loss = self.neuron.loss(
                np.array([[1.0, 1.0]]),
                np.array([0.0])
            )

        self.assertTrue(
            np.all(np.isfinite(predictions))
        )

        self.assertTrue(np.isfinite(loss))

        np.testing.assert_allclose(
            predictions,
            [0.0, 0.5, 1.0]
        )

    def test_analytic_gradients(self):

        weight_gradients, bias_gradient = (
            self.neuron.backward(
                self.inputs,
                self.targets
            )
        )

        np.testing.assert_allclose(
            weight_gradients,
            [-0.4255574832, 0.0],
            atol=1e-8
        )

        self.assertAlmostEqual(
            bias_gradient,
            -0.4255574832,
            places=8
        )

    def test_numerical_gradients(self):

        # Establish a multi-sample test dataset
        inputs = np.array([
            [1.0, 0.0],
            [0.0, 1.0],
            [1.0, 1.0]
        ])

        targets = np.array([1.0, 0.0, 1.0])

        # Define the finite-difference step
        epsilon = 1e-5

        analytic_weights, analytic_bias = (
            self.neuron.backward(inputs, targets)
        )

        numerical_weights = np.zeros(2)

        # Calculate each numerical weight gradient
        for index in range(2):

            original = self.neuron.weights[index]

            self.neuron.weights[index] = original + epsilon

            positive_loss = self.neuron.loss(
                inputs,
                targets
            )

            self.neuron.weights[index] = original - epsilon

            negative_loss = self.neuron.loss(
                inputs,
                targets
            )

            numerical_weights[index] = (
                positive_loss - negative_loss
            ) / (2 * epsilon)

            # Restore the original parameter
            self.neuron.weights[index] = original

        # Calculate the numerical bias gradient
        original_bias = self.neuron.bias

        self.neuron.bias = original_bias + epsilon
        positive_loss = self.neuron.loss(inputs, targets)

        self.neuron.bias = original_bias - epsilon
        negative_loss = self.neuron.loss(inputs, targets)

        numerical_bias = (
            positive_loss - negative_loss
        ) / (2 * epsilon)

        self.neuron.bias = original_bias

        # Compare analytic and numerical gradients
        np.testing.assert_allclose(
            analytic_weights,
            numerical_weights,
            atol=1e-7
        )

        self.assertAlmostEqual(
            analytic_bias,
            numerical_bias,
            places=7
        )

    def test_training_reduces_loss(self):

        initial_loss = self.neuron.loss(
            self.inputs,
            self.targets
        )

        updated_loss = self.neuron.train_step(
            self.inputs,
            self.targets,
            learning_rate=0.1
        )

        self.assertLess(updated_loss, initial_loss)

        self.assertAlmostEqual(
            updated_loss,
            0.5190168474,
            places=8
        )

    def test_and_gate_training(self):

        # Establish the AND logic truth table
        inputs = np.array([
            [0.0, 0.0],
            [0.0, 1.0],
            [1.0, 0.0],
            [1.0, 1.0]
        ])

        targets = np.array([0, 0, 0, 1])

        neuron = Neuron(2, seed=42)

        # Train the neuron on the dataset
        for epoch in range(1500):

            neuron.train_step(
                inputs,
                targets,
                learning_rate=0.5
            )

        predictions = neuron.predict(inputs)

        # Verify that the neuron learned AND
        np.testing.assert_array_equal(
            predictions,
            targets
        )


if __name__ == "__main__":
    unittest.main()
