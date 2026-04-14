"""
CLI: Run the Visura agent.

Usage:
    # Dry-run (synthetic data, no network needed — good for testing):
    python scripts/run_agent.py --category "summer dresses" --mode dry-run

    # HuggingFace dataset (free, streams from HF — primary mode):
    python scripts/run_agent.py --category "summer dresses"
    python scripts/run_agent.py --category "bohemian sandals" --max 300

    # Check agent loop fires by forcing a low confidence threshold:
    python scripts/run_agent.py --category "electronics" --confidence 0.99
"""
import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add the parent directory to sys.path to enable imports from the root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.agent import build_agent, AgentState


def main():
    parser = argparse.ArgumentParser(description="Run the Visura data collection agent")
    parser.add_argument("--category", required=True, help="Product category to collect")
    parser.add_argument("--mode", choices=["huggingface", "dry-run"], default="huggingface")
    parser.add_argument("--max", type=int, default=200, help="Max products per cycle")
    parser.add_argument(
        "--confidence", type=float, default=None,
        help="Override AGENT_CONFIDENCE_THRESHOLD for this run (e.g. 0.99 to force loop)"
    )
    args = parser.parse_args()

    if args.confidence is not None:
        os.environ["AGENT_CONFIDENCE_THRESHOLD"] = str(args.confidence)
    os.environ["AGENT_MAX_COLLECT_PER_RUN"] = str(args.max)
    # Pass mode down to scraper via env so collect_node can read it
    os.environ["VISURA_COLLECT_MODE"] = args.mode

    agent = build_agent()
    initial_state: AgentState = {
        "messages": [],
        "category": args.category,
        "target_count": args.max,
        "focus_subcategories": [args.category],
        "collected_ids": [],
        "low_confidence_categories": [],
        "iteration": 0,
        "done": False,
    }

    print(f"\nVisura Agent starting")
    print(f"  category  : {args.category}")
    print(f"  mode      : {args.mode}")
    print(f"  max/cycle : {args.max}")
    print(f"  threshold : {os.getenv('AGENT_CONFIDENCE_THRESHOLD')}\n")

    for step in agent.stream(initial_state):
        node = list(step.keys())[0]
        state = step[node]
        collected = len(state.get("collected_ids", []))
        iteration = state.get("iteration", 0)
        low = state.get("low_confidence_categories", [])
        print(f"  [{node}] iter={iteration} collected={collected} low_conf={low or '—'}")

    # Update the status file and append the run to history
    status = {
        "state": "IDLE",
        "last_run": {
            "category": args.category,
            "products_collected": len(state.get("collected_ids", [])),
            "triggered_by": "manual" if args.confidence is None else "low_confidence",
            "completed_at": datetime.utcnow().isoformat() + "Z",
        },
        "low_confidence_categories": state.get("low_confidence_categories", []),
    }

    data_dir = Path(__file__).resolve().parents[1] / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    status_file = data_dir / "agent_status.json"
    history_file = data_dir / "agent_history.json"

    with open(status_file, "w", encoding="utf-8") as f:
        json.dump(status, f, indent=2)

    run_entry = status["last_run"]
    history = []
    if history_file.exists():
        with open(history_file, "r", encoding="utf-8") as f:
            try:
                history = json.load(f)
            except json.JSONDecodeError:
                history = []

    history.append(run_entry)
    with open(history_file, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)

    print("\nAgent run complete.")


if __name__ == "__main__":
    main()
