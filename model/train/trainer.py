"""
Model Trainer
-------------
Iteration 1: XGBoost regressor on fused feature vectors.
              Fast to train, interpretable SHAP values for feature importance.
Iteration 2: Fine-tuned classifier with a learned fusion head.

Training data shape: (N, 1408) → target: return_rate (float, 0–1)
"""
from __future__ import annotations
import numpy as np
import mlflow
import mlflow.sklearn
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


def train(
    X: np.ndarray,
    y: np.ndarray,
    experiment_name: str = "visura-return-predictor",
    params: dict | None = None,
) -> str:
    """
    Trains XGBoost model, logs to MLflow, returns run_id.

    Args:
        X: (N, 1408) fused feature matrix
        y: (N,) return rates [0, 1]
    Returns:
        MLflow run_id for registration
    """
    params = params or {
        "n_estimators": 300,
        "max_depth": 6,
        "learning_rate": 0.05,
        "subsample": 0.8,
        "colsample_bytree": 0.8,
    }

    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

    mlflow.set_experiment(experiment_name)
    with mlflow.start_run() as run:
        model = XGBRegressor(**params)
        model.fit(X_train, y_train, eval_set=[(X_val, y_val)], verbose=False)

        preds = model.predict(X_val)
        mae = mean_absolute_error(y_val, preds)
        r2 = r2_score(y_val, preds)

        mlflow.log_params(params)
        mlflow.log_metrics({"val_mae": mae, "val_r2": r2})
        mlflow.sklearn.log_model(model, "model")

        return run.info.run_id
