"""
Multimodal Fusion
-----------------
Combines text and image embeddings into a single feature vector
passed to the return-rate prediction model.

Feature vector layout (1408-dim):
  [0:384]     marketing_text_emb
  [384:768]   review_text_emb
  [768:1152]  image_delta          (mkt_image - avg_review_image)
  [1152:1153] text_cosine_sim      (scalar)
  [1153:1154] image_cosine_sim     (scalar)
  [1154:1158] tabular features     (price, rating, review_count, rating_delta)

The two cosine similarity scalars are the "discrepancy scores" — they are
the most interpretable features and the primary interview talking point.
"""
from __future__ import annotations
import numpy as np
from dataclasses import dataclass


@dataclass
class FusedSample:
    product_id: str
    feature_vector: np.ndarray   # (1408,) float32
    text_discrepancy_score: float
    image_discrepancy_score: float
    return_rate: float | None    # supervised label


def fuse(
    product_id: str,
    text_embeddings: dict[str, np.ndarray],
    image_embeddings: dict[str, np.ndarray],
    tabular: dict[str, float],
    return_rate: float | None = None,
) -> FusedSample:
    """
    Constructs the fused feature vector from pipeline outputs.

    tabular keys expected:
        price, avg_rating, review_count, rating_vs_category_avg
    """
    tab_vec = np.array([
        tabular.get("price", 0.0),
        tabular.get("avg_rating", 0.0),
        tabular.get("review_count", 0.0),
        tabular.get("rating_vs_category_avg", 0.0),
    ], dtype=np.float32)

    feature_vector = np.concatenate([
        text_embeddings["marketing_emb"],
        text_embeddings["review_emb"],
        image_embeddings["image_delta"],
        [text_embeddings["text_cosine_sim"]],
        [image_embeddings["image_cosine_sim"]],
        tab_vec,
    ]).astype(np.float32)

    return FusedSample(
        product_id=product_id,
        feature_vector=feature_vector,
        text_discrepancy_score=1.0 - text_embeddings["text_cosine_sim"],
        image_discrepancy_score=1.0 - image_embeddings["image_cosine_sim"],
        return_rate=return_rate,
    )
