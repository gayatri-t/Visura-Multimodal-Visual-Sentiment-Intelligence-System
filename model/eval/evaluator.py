"""
Model Evaluator
---------------
Per-category evaluation + data drift detection using Evidently.

Key metrics tracked per run:
  - MAE, R² overall and per product category
  - Confidence calibration (predicted vs actual return rates)
  - Feature drift: text_discrepancy_score, image_discrepancy_score
  - Low-confidence samples → fed back to agent for targeted re-collection
"""
from __future__ import annotations
import numpy as np
import pandas as pd
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset, RegressionPreset


def evaluate_by_category(
    predictions: pd.DataFrame,   # columns: product_id, category, y_true, y_pred, confidence
) -> dict[str, dict]:
    """
    Returns per-category metrics dict:
        {category: {mae, r2, avg_confidence, sample_count}}
    """
    results = {}
    for cat, grp in predictions.groupby("category"):
        from sklearn.metrics import mean_absolute_error, r2_score
        results[cat] = {
            "mae": mean_absolute_error(grp["y_true"], grp["y_pred"]),
            "r2": r2_score(grp["y_true"], grp["y_pred"]),
            "avg_confidence": grp["confidence"].mean(),
            "sample_count": len(grp),
        }
    return results


def detect_drift(
    reference: pd.DataFrame,
    current: pd.DataFrame,
) -> dict:
    """
    Runs Evidently data drift report on key features.
    Returns drift summary dict for storage + dashboard alerting.
    """
    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=reference, current_data=current)
    return report.as_dict()
