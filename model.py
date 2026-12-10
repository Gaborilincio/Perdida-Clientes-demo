from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import pandas as pd

FEATURE_COLUMNS = [
    "CreditScore",
    "Age",
    "Tenure",
    "Balance",
    "NumOfProducts",
    "HasCrCard",
    "IsActiveMember",
    "EstimatedSalary",
    "Geography_Germany",
    "Geography_Spain",
    "Gender_Male",
]
CATEGORIES = {"Geography": {"France", "Germany", "Spain"}, "Gender": {"Female", "Male"}}


def _validate_values(values: dict[str, Any]) -> None:
    for field, allowed in CATEGORIES.items():
        if values[field] not in allowed:
            raise ValueError(f"{field} must be one of: {', '.join(sorted(allowed))}")

    ranges = {
        "CreditScore": (300, 900),
        "Age": (18, 100),
        "Tenure": (0, 10),
        "Balance": (0, 1_000_000),
        "NumOfProducts": (1, 4),
        "HasCrCard": (0, 1),
        "IsActiveMember": (0, 1),
        "EstimatedSalary": (0, 1_000_000),
    }
    for field, (minimum, maximum) in ranges.items():
        value = values[field]
        if not minimum <= value <= maximum:
            raise ValueError(f"{field} must be between {minimum} and {maximum}")


def build_features(values: dict[str, Any]) -> pd.DataFrame:
    _validate_values(values)
    frame = pd.DataFrame([values])
    encoded = pd.get_dummies(frame, columns=["Geography", "Gender"], drop_first=True)
    return encoded.reindex(columns=FEATURE_COLUMNS, fill_value=0)


def train_features(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    clean = frame.drop(columns=["RowNumber", "CustomerId", "Surname"])
    encoded = pd.get_dummies(clean, columns=["Geography", "Gender"], drop_first=True)
    return encoded.drop(columns=["Exited"]).reindex(columns=FEATURE_COLUMNS, fill_value=0), encoded["Exited"]


def load_bundle(path: str | Path = "artifacts/model.joblib") -> dict[str, Any]:
    return joblib.load(path)


def predict_churn(values: dict[str, Any], bundle: dict[str, Any]) -> tuple[float, bool]:
    features = build_features(values)
    scaled = bundle["scaler"].transform(features)
    probability = float(bundle["model"].predict_proba(scaled)[0, 1])
    return probability, probability >= bundle.get("threshold", 0.4)
