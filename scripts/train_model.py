"""
CLI: Train a new model version from processed embeddings.

Usage:
    python scripts/train_model.py --experiment "v2-bohemian-sandals"
"""
import argparse
import numpy as np
from model.train.trainer import train
from model.registry.registry import promote_to_production


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--experiment", default="visura-return-predictor")
    parser.add_argument("--auto-promote", action="store_true")
    args = parser.parse_args()

    # TODO: load from DB / data/processed/
    X = np.random.randn(1000, 1408).astype(np.float32)
    y = np.random.uniform(0.05, 0.55, 1000).astype(np.float32)

    print(f"Training on {len(X)} samples...")
    run_id = train(X, y, experiment_name=args.experiment)
    print(f"Run ID: {run_id}")

    if args.auto_promote:
        promoted = promote_to_production(run_id)
        print(f"Auto-promotion: {'SUCCESS' if promoted else 'skipped (no improvement)'}")


if __name__ == "__main__":
    main()
