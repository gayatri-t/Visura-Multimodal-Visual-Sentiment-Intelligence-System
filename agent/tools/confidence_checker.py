"""
Tool: get_low_confidence_categories
-------------------------------------
Queries the prediction store for avg confidence per category.
Returns categories below threshold — agent re-collects for these.
"""
from __future__ import annotations


def get_low_confidence_categories(threshold: float = 0.65) -> list[str]:
    """
    Production query:
        SELECT category, AVG(confidence)
        FROM predictions
        GROUP BY category
        HAVING AVG(confidence) < :threshold
    """
    # TODO: wire to DB
    return []
