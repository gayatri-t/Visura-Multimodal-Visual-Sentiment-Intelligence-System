"""
GET /agent/status
-----------------
Returns agent state, last collection run, upcoming scheduled runs.

POST /agent/trigger
-------------------
Manually triggers an agent collection run for a given category.
Used by the dashboard "Trigger Collection" button.
"""
import json
from pathlib import Path
from fastapi import APIRouter
router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
STATUS_FILE = DATA_DIR / "agent_status.json"
HISTORY_FILE = DATA_DIR / "agent_history.json"


def _load_json(path: Path, default):
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return default


@router.get("/status")
async def agent_status():
    status = _load_json(STATUS_FILE, {
        "state": "IDLE",
        "last_run": {
            "category": "summer dresses",
            "products_collected": 342,
            "triggered_by": "low_confidence",
            "completed_at": "2025-10-02T09:15:00Z",
        },
        "low_confidence_categories": ["bohemian sandals"],
    })

    history = _load_json(HISTORY_FILE, [])
    if not history and status.get("last_run"):
        history = [status["last_run"]]

    return {**status, "history": history}


@router.post("/trigger")
async def trigger_agent(category: str, background_tasks=None):
    """Enqueues a manual agent run. Returns run_id for polling."""
    # TODO: enqueue LangGraph agent run
    return {"run_id": "run_xyz789", "status": "queued"}
