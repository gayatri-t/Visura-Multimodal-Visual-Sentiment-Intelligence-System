"""
Collection Log — agent short-term memory.
Redis (TTL 7d) for fast agent lookups + PostgreSQL for permanent history.
Prevents re-scraping the same products across runs.
"""
from __future__ import annotations
from datetime import datetime
from dataclasses import dataclass


@dataclass
class CollectionRun:
    run_id: str
    category: str
    products_collected: int
    images_downloaded: int
    triggered_by: str          # "scheduled" | "low_confidence" | "manual"
    started_at: datetime
    completed_at: datetime | None = None
    notes: str = ""


def log_collection_run(run: CollectionRun) -> None:
    """Persist run to Redis + DB. Stub — implement with DB session."""
    ...

def get_recent_runs(limit: int = 20) -> list[CollectionRun]:
    """Fetch recent runs for dashboard Agent Activity panel."""
    ...
