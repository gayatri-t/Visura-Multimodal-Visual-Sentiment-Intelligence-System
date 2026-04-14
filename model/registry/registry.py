"""
Model Registry
--------------
Thin wrapper around MLflow model registry.
Provides champion model loading for the FastAPI inference endpoint.

Versioning strategy:
  - "staging": latest trained model
  - "production": manually promoted after eval review
  - Auto-promotion if val_mae improves by > 5% over current production
"""
from __future__ import annotations
import mlflow
import mlflow.pyfunc


def get_champion_model():
    """Load the current production model for inference."""
    return mlflow.pyfunc.load_model("models:/visura-return-predictor/Production")


def promote_to_production(run_id: str, auto_threshold_mae: float = 0.05) -> bool:
    """
    Promotes a run to Production if it beats current champion by threshold.
    Returns True if promoted.
    """
    client = mlflow.MlflowClient()
    # TODO: compare run metrics, register, transition stage
    ...
    return False
