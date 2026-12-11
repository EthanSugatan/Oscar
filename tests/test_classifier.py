
"""
Project OSCAR - MATEO
Machineford Interdisciplinary

Component: Multiclass Network Testing
Date Created: 2026-12-10

Purpose:
Validate multiclass neural network mathematics,
parameter persistence, and synthetic datasets.
"""

import unittest
import tempfile
import numpy as np

from pathlib import Path
from mateo.neural.classifier import Classifier
from experiments.shapes import generate_dataset


class TestClassifier(unittest.TestCase):

    def setUp(self):

        self.model = Classifier(
            (2, 4, 3),
            seed=42
        )

        self.inputs = np.array([
            [1.0, 0.5],
            [0.4, 1.0],
            [1.0, 1.0]
        ])

        self.targets = np.array([0, 1, 2])

    def test_parameter_count(self):

        self.assertEqual(
            self.model.parameter_count(),
            27
        )

        visual_model = Classifier(
            (576, 64, 32, 4)
        )

        self.assertEqual(
            visual_model.parameter_count(),
            39140
        )

    def test_relu(self):

        result = self.model.relu(
            np.array([-2.0, 0.0, 3.0])
        )

        np.testing.assert_array_equal(
            result,
            [0.0, 0.0, 3.0]
        )

    def test_softmax(self):

        values = np.array([
            [1000.0, 1001.0, 999.0]
        ])

        result = self.model.softmax(values)

        self.assertTrue(
            np.all(np.isfinite(result))
        )

        self.assertAlmostEqual(
            float(np.sum(result)),
            1.0
        )

        self.assertEqual(
            np.argmax(result),
            1
        )

    def test_forward_dimensions(self):

        predictions = self.model.forward(
            self.inputs
        )

        self.assertEqual(
            predictions.shape,
            (3, 3)
        )

        np.testing.assert_allclose(
            predictions.sum(axis=1),
            np.ones(3)
        )

    def test_uniform_loss(self):

        for weights in self.model.weights:
            weights[:] = 0.0

        for biases in self.model.biases:
            biases[:] = 0.0

        self.assertAlmostEqual(
            self.model.loss(
                self.inputs,
                self.targets
            ),
            np.log(3.0),
            places=8
        )

    def test_numerical_gradients(self):

        # Keep ReLU inputs away from zero
        self.model.weights[0][:] = 0.2
        self.model.biases[0][:] = 0.5

        weight_gradients, bias_gradients = (
            self.model.backward(
                self.inputs,
                self.targets
            )
        )

        epsilon = 1e-5

        parameters = (
            self.model.weights
            + self.model.biases
        )

        gradients = (
            weight_gradients
            + bias_gradients
        )

        # Validate every trainable parameter
        for parameter, analytic in zip(
            parameters,
            gradients
        ):

            numerical = np.zeros_like(parameter)

            for index in np.ndindex(parameter.shape):

                original = parameter[index]

                parameter[index] = original + epsilon

                positive = self.model.loss(
                    self.inputs,
                    self.targets
                )

                parameter[index] = original - epsilon

                negative = self.model.loss(
                    self.inputs,
                    self.targets
                )

                numerical[index] = (
                    positive - negative
                ) / (2 * epsilon)

                parameter[index] = original

            np.testing.assert_allclose(
                analytic,
                numerical,
                rtol=1e-5,
                atol=1e-7
            )

    def test_training_reduces_loss(self):

        initial_loss = self.model.loss(
            self.inputs,
            self.targets
        )

        self.model.train_step(
            self.inputs,
            self.targets
        )

        self.assertLess(
            self.model.loss(
                self.inputs,
                self.targets
            ),
            initial_loss
        )

    def test_save_and_load(self):

        # Perform a training update
        self.model.train_step(
            self.inputs,
            self.targets
        )

        # Save and reload the model
        with tempfile.TemporaryDirectory() as directory:

            path = Path(directory) / "model.npz"

            self.model.save(path)

            restored = Classifier.load(path)

            self.assertEqual(
                restored.layer_sizes,
                self.model.layer_sizes
            )

            np.testing.assert_array_equal(
                restored.forward(self.inputs),
                self.model.forward(self.inputs)
            )


class TestSyntheticDataset(unittest.TestCase):

    def test_dataset_dimensions(self):

        inputs, labels = generate_dataset(
            5,
            seed=101
        )

        self.assertEqual(
            inputs.shape,
            (20, 576)
        )

        self.assertEqual(
            labels.shape,
            (20,)
        )

        np.testing.assert_array_equal(
            np.bincount(labels),
            [5, 5, 5, 5]
        )

        self.assertTrue(
            np.all((inputs >= 0) & (inputs <= 1))
        )

    def test_dataset_reproducibility(self):

        first, first_labels = generate_dataset(
            5,
            seed=101
        )

        second, second_labels = generate_dataset(
            5,
            seed=101
        )

        different, different_labels = generate_dataset(
            5,
            seed=202
        )

        np.testing.assert_array_equal(
            first,
            second
        )

        np.testing.assert_array_equal(
            first_labels,
            second_labels
        )

        self.assertFalse(
            np.array_equal(first, different)
        )


if __name__ == "__main__":
    unittest.main()
