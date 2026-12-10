import unittest
from pathlib import Path

import pandas as pd

from model import build_features, load_bundle, predict_churn


class ModelFeatureTests(unittest.TestCase):
    def test_build_features_matches_training_columns(self):
        values = {
            "CreditScore": 650,
            "Geography": "France",
            "Gender": "Female",
            "Age": 35,
            "Tenure": 5,
            "Balance": 50000,
            "NumOfProducts": 1,
            "HasCrCard": 1,
            "IsActiveMember": 1,
            "EstimatedSalary": 90000,
        }

        result = build_features(values)

        self.assertIsInstance(result, pd.DataFrame)
        self.assertEqual(result.shape, (1, 11))
        self.assertEqual(result.iloc[0]["Geography_Germany"], 0)
        self.assertEqual(result.iloc[0]["Gender_Male"], 0)

    def test_build_features_rejects_unknown_category(self):
        values = {
            "CreditScore": 650,
            "Geography": "Chile",
            "Gender": "Female",
            "Age": 35,
            "Tenure": 5,
            "Balance": 50000,
            "NumOfProducts": 1,
            "HasCrCard": 1,
            "IsActiveMember": 1,
            "EstimatedSalary": 90000,
        }

        with self.assertRaises(ValueError):
            build_features(values)

    def test_saved_model_returns_probability_and_class(self):
        values = {
            "CreditScore": 650,
            "Geography": "France",
            "Gender": "Female",
            "Age": 35,
            "Tenure": 5,
            "Balance": 50000,
            "NumOfProducts": 1,
            "HasCrCard": 1,
            "IsActiveMember": 1,
            "EstimatedSalary": 90000,
        }

        bundle = load_bundle(Path("artifacts/model.joblib"))
        probability, prediction = predict_churn(values, bundle)

        self.assertGreaterEqual(probability, 0)
        self.assertLessEqual(probability, 1)
        self.assertIsInstance(prediction, bool)


if __name__ == "__main__":
    unittest.main()
