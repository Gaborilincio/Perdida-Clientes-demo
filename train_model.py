from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from model import train_features


def train(data_path: str, output_path: str) -> None:
    frame = pd.read_csv(data_path)
    features, target = train_features(frame)
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.2, random_state=42
    )
    scaler = StandardScaler()
    x_train_scaled = scaler.fit_transform(x_train)
    x_test_scaled = scaler.transform(x_test)
    model = LogisticRegression(random_state=42, class_weight="balanced", C=1.0)
    model.fit(x_train_scaled, y_train)
    probabilities = model.predict_proba(x_test_scaled)[:, 1]
    predictions = (probabilities >= 0.4).astype(int)
    report = classification_report(y_test, predictions, output_dict=True)

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(
        {"model": model, "scaler": scaler, "threshold": 0.4, "report": report},
        destination,
    )
    print(f"Saved model to {destination}")
    print(f"Validation recall: {report['1']['recall']:.3f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="Churn_Modelling.csv")
    parser.add_argument("--output", default="artifacts/model.joblib")
    args = parser.parse_args()
    train(args.data, args.output)
