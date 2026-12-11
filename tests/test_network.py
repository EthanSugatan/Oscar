
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Multilayer Neural Network Testing
Date Created: 2026-12-10

Purpose:
Validate multilayer neural network mathematics,
backpropagation, parameter initialization,
and nonlinear classification.
"""

import unittest
import numpy as np

from mateo.neural.network import NeuralNetwork


class TestNeuralNetwork(unittest.TestCase):

    def setUp(self):

        # Establish the XOR training dataset
        self.inputs = np.array([
            [0.0, 0.0],
            [0.0, 1.0],
            [1.0, 0.0],
            [1.0, 1.0]
        ])

        self.targets = np.array([0, 1, 1, 0])

        # Initialize the neural network
        self.network = NeuralNetwork(
            input_count=2,
            hidden_count=2,
            seed=42
        )

    def test_parameter_dimensions(self):

        # Verify hidden layer dimensions
        self.assertEqual(
            self.network.hidden.weights.shape,
            (2, 2)
        )

        self.assertEqual(
            self.network.hidden.bias.shape,
            (2,)
        )

        # Verify output layer dimensions
        self.assertEqual(
            self.network.output.weights.shape,
            (2, 1)
        )

        self.assertEqual(
            self.network.output.bias.shape,
            (1,)
        )

    def test_reproducible_initialization(self):

        # Initialize an identical network
        second = NeuralNetwork(2, 2, seed=42)

        np.testing.assert_array_equal(
            self.network.hidden.weights,
            second.hidden.weights
        )

        np.testing.assert_array_equal(
            self.network.output.weights,
            second.output.weights
        )

        np.testing.assert_array_equal(
            self.network.hidden.bias,
            second.hidden.bias
        )

        np.testing.assert_array_equal(
            self.network.output.bias,
            second.output.bias
        )

    def test_forward_propagation(self):

        predictions = self.network.forward(
            self.inputs
        )

        # Verify the prediction dimensions
        self.assertEqual(
            predictions.shape,
            (4,)
        )

        # Verify valid sigmoid outputs
        self.assertTrue(
            np.all(predictions >= 0)
        )

        self.assertTrue(
            np.all(predictions <= 1)
        )

    def test_zero_parameter_loss(self):

        # Set all trainable parameters to zero
        self.network.hidden.weights[:] = 0.0
        self.network.hidden.bias[:] = 0.0

        self.network.output.weights[:] = 0.0
        self.network.output.bias[:] = 0.0

        # Calculate the expected neutral prediction
        predictions = self.network.forward(
            self.inputs
        )

        np.testing.assert_allclose(
            predictions,
            [0.5, 0.5, 0.5, 0.5]
        )

        # Verify binary cross-entropy at a neutral prediction
        self.assertAlmostEqual(
            self.network.loss(
                self.inputs,
                self.targets
            ),
            np.log(2.0),
            places=8
        )

    def test_numerical_gradients(self):

        # Calculate analytic gradients
        gradients = self.network.backward(
            self.inputs,
            self.targets
        )

        # Establish the numerical derivative step
        epsilon = 1e-5

        # Organize all trainable parameters
        parameters = {
            "hidden_weights": self.network.hidden.weights,
            "hidden_bias": self.network.hidden.bias,
            "output_weights": self.network.output.weights,
            "output_bias": self.network.output.bias
        }

        # Verify every trainable parameter
        for name, parameter in parameters.items():

            numerical = np.zeros_like(parameter)

            for index in np.ndindex(parameter.shape):

                original = parameter[index]

                # Calculate the positive perturbation
                parameter[index] = original + epsilon

                positive_loss = self.network.loss(
                    self.inputs,
                    self.targets
                )

                # Calculate the negative perturbation
                parameter[index] = original - epsilon

                negative_loss = self.network.loss(
                    self.inputs,
                    self.targets
                )

                # Approximate the parameter derivative
                numerical[index] = (
                    positive_loss - negative_loss
                ) / (2 * epsilon)

                # Restore the original parameter
                parameter[index] = original

            # Compare analytic and numerical gradients
            np.testing.assert_allclose(
                gradients[name],
                numerical,
                rtol=1e-5,
                atol=1e-7
            )

    def test_training_reduces_loss(self):

        # Record the initial network loss
        initial_loss = self.network.loss(
            self.inputs,
            self.targets
        )

        # Execute one training iteration
        updated_loss = self.network.train_step(
            self.inputs,
            self.targets,
            learning_rate=0.1
        )

        # Verify that training reduced the loss
        self.assertLess(
            updated_loss,
            initial_loss
        )

    def test_xor_training(self):

        # Train the network on the XOR dataset
        for epoch in range(5000):

            self.network.train_step(
                self.inputs,
                self.targets,
                learning_rate=0.5
            )

        # Verify nonlinear classification
        predictions = self.network.predict(
            self.inputs
        )

        np.testing.assert_array_equal(
            predictions,
            self.targets
        )

        # Verify successful loss convergence
        final_loss = self.network.loss(
            self.inputs,
            self.targets
        )

        self.assertLess(final_loss, 0.02)

    def test_invalid_training_parameters(self):

        # Verify rejection of invalid input dimensions
        with self.assertRaises(ValueError):

            self.network.forward(
                np.array([[1.0, 2.0, 3.0]])
            )

        # Verify rejection of invalid targets
        with self.assertRaises(ValueError):

            self.network.loss(
                self.inputs,
                np.array([0, 1, 2, 0])
            )

        # Verify rejection of invalid learning rates
        with self.assertRaises(ValueError):

            self.network.train_step(
                self.inputs,
                self.targets,
                learning_rate=-0.1
            )


if __name__ == "__main__":
    unittest.main()
