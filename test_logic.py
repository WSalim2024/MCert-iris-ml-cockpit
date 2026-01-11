import unittest
import joblib
import os
import numpy as np


class TestModel(unittest.TestCase):
    def test_model_exists(self):
        """Is the file actually there?"""
        self.assertTrue(os.path.exists('models/iris_model.pkl'), "Model file not found!")

    def test_prediction_shape(self):
        """Does it return a single class label (0, 1, or 2)?"""
        model = joblib.load('models/iris_model.pkl')
        # Test with a dummy input
        test_input = np.array([[5.1, 3.5, 1.4, 0.2]])
        prediction = model.predict(test_input)

        self.assertIsInstance(prediction[0], (int, np.integer))
        self.assertTrue(0 <= prediction[0] <= 2)


if __name__ == '__main__':
    unittest.main()