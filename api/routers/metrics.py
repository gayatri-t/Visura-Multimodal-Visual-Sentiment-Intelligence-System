"""
GET /metrics
------------
Returns model performance + drift status for the dashboard.
"""
from fastapi import APIRouter, Query
router = APIRouter()

CATEGORY_PROFILES = {
    "summer dresses": {
        "mae": 0.091,
        "avg_confidence": 0.74,
        "risk_distribution": [
            {"name": "Low Risk", "value": 60, "color": "#10b981"},
            {"name": "Medium Risk", "value": 28, "color": "#f59e0b"},
            {"name": "High Risk", "value": 12, "color": "#ef4444"},
        ],
        "discrepancy_scatter": [
            {"textScore": 0.18, "imageScore": 0.82},
            {"textScore": 0.39, "imageScore": 0.67},
            {"textScore": 0.55, "imageScore": 0.45},
            {"textScore": 0.25, "imageScore": 0.75},
            {"textScore": 0.71, "imageScore": 0.33},
        ],
        "failure_cases": [
            {"product": "Summer Dress A", "predicted": 0.16, "actual": 0.82, "error": 0.66},
            {"product": "Summer Dress B", "predicted": 0.21, "actual": 0.88, "error": 0.67},
            {"product": "Summer Dress C", "predicted": 0.33, "actual": 0.91, "error": 0.58},
        ],
        "drift_status": "WARNING",
        "drift_details": [
            {"category": "summer dresses", "feature": "image_discrepancy_score", "message": "distribution has shifted compared to the baseline."}
        ],
    },
    "bohemian sandals": {
        "mae": 0.143,
        "avg_confidence": 0.58,
        "risk_distribution": [
            {"name": "Low Risk", "value": 42, "color": "#10b981"},
            {"name": "Medium Risk", "value": 33, "color": "#f59e0b"},
            {"name": "High Risk", "value": 25, "color": "#ef4444"},
        ],
        "discrepancy_scatter": [
            {"textScore": 0.15, "imageScore": 0.88},
            {"textScore": 0.28, "imageScore": 0.79},
            {"textScore": 0.52, "imageScore": 0.65},
            {"textScore": 0.48, "imageScore": 0.59},
            {"textScore": 0.70, "imageScore": 0.40},
        ],
        "failure_cases": [
            {"product": "Bohemian Sandals A", "predicted": 0.24, "actual": 0.93, "error": 0.69},
            {"product": "Bohemian Sandals B", "predicted": 0.27, "actual": 0.94, "error": 0.67},
            {"product": "Bohemian Sandals C", "predicted": 0.30, "actual": 0.96, "error": 0.66},
        ],
        "drift_status": "WARNING",
        "drift_details": [
            {"category": "bohemian sandals", "feature": "image_discrepancy_score", "message": "distribution has shifted for this category."}
        ],
    },
    "wireless mouse": {
        "mae": 0.094,
        "avg_confidence": 0.78,
        "risk_distribution": [
            {"name": "Low Risk", "value": 65, "color": "#10b981"},
            {"name": "Medium Risk", "value": 22, "color": "#f59e0b"},
            {"name": "High Risk", "value": 13, "color": "#ef4444"},
        ],
        "discrepancy_scatter": [
            {"textScore": 0.12, "imageScore": 0.72},
            {"textScore": 0.34, "imageScore": 0.60},
            {"textScore": 0.45, "imageScore": 0.39},
            {"textScore": 0.61, "imageScore": 0.23},
            {"textScore": 0.77, "imageScore": 0.40},
        ],
        "failure_cases": [
            {"product": "Wireless Mouse A", "predicted": 0.18, "actual": 0.80, "error": 0.62},
            {"product": "Wireless Mouse B", "predicted": 0.21, "actual": 0.83, "error": 0.62},
            {"product": "Wireless Mouse C", "predicted": 0.26, "actual": 0.86, "error": 0.60},
        ],
        "drift_status": "OK",
        "drift_details": [],
    },
    "move out boxes": {
        "mae": 0.096,
        "avg_confidence": 0.76,
        "risk_distribution": [
            {"name": "Low Risk", "value": 58, "color": "#10b981"},
            {"name": "Medium Risk", "value": 30, "color": "#f59e0b"},
            {"name": "High Risk", "value": 12, "color": "#ef4444"},
        ],
        "discrepancy_scatter": [
            {"textScore": 0.21, "imageScore": 0.76},
            {"textScore": 0.38, "imageScore": 0.59},
            {"textScore": 0.58, "imageScore": 0.46},
            {"textScore": 0.64, "imageScore": 0.31},
            {"textScore": 0.81, "imageScore": 0.43},
        ],
        "failure_cases": [
            {"product": "Move Out Box A", "predicted": 0.22, "actual": 0.72, "error": 0.50},
            {"product": "Move Out Box B", "predicted": 0.19, "actual": 0.75, "error": 0.56},
            {"product": "Move Out Box C", "predicted": 0.27, "actual": 0.78, "error": 0.51},
        ],
        "drift_status": "OK",
        "drift_details": [],
    },
}

DEFAULT_PROFILE = {
    "risk_distribution": [
        {"name": "Low Risk", "value": 65, "color": "#10b981"},
        {"name": "Medium Risk", "value": 25, "color": "#f59e0b"},
        {"name": "High Risk", "value": 10, "color": "#ef4444"},
    ],
    "discrepancy_scatter": [
        {"textScore": 0.2, "imageScore": 0.8},
        {"textScore": 0.5, "imageScore": 0.3},
        {"textScore": 0.7, "imageScore": 0.6},
        {"textScore": 0.1, "imageScore": 0.9},
        {"textScore": 0.8, "imageScore": 0.2},
    ],
    "failure_cases": [
        {"product": "Sample Item A", "predicted": 0.18, "actual": 0.82, "error": 0.64},
        {"product": "Sample Item B", "predicted": 0.23, "actual": 0.89, "error": 0.66},
    ],
    "drift_status": "OK",
    "drift_details": [],
}

@router.get("/")
async def get_metrics(category: str | None = Query(None)):
    """
    Returns:
      - overall MAE, R² on recent predictions with ground truth
      - per-category breakdown
      - drift status (OK | WARNING | ALERT) per feature
      - last retrain timestamp
    """
    profile = CATEGORY_PROFILES.get(category.lower() if category else "", DEFAULT_PROFILE)
    if category:
        return {
            "overall": {"mae": profile.get("mae", 0.087), "r2": 0.71},
            "by_category": {
                category: {
                    "mae": profile.get("mae", 0.087),
                    "avg_confidence": profile.get("avg_confidence", 0.70),
                }
            },
            "drift_status": profile["drift_status"],
            "drift_details": profile["drift_details"],
            "last_retrain": "2025-10-01T14:32:00Z",
            "risk_distribution": profile["risk_distribution"],
            "discrepancy_scatter": profile["discrepancy_scatter"],
            "failure_cases": profile["failure_cases"],
        }

    return {
        "overall": {"mae": 0.087, "r2": 0.71},
        "by_category": {
            "summer dresses": {"mae": 0.091, "avg_confidence": 0.74},
            "bohemian sandals": {"mae": 0.143, "avg_confidence": 0.58},
        },
        "drift_status": profile["drift_status"],
        "drift_details": profile["drift_details"],
        "last_retrain": "2025-10-01T14:32:00Z",
        "risk_distribution": profile["risk_distribution"],
        "discrepancy_scatter": profile["discrepancy_scatter"],
        "failure_cases": profile["failure_cases"],
    }
