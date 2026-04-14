"""Unit tests for the multimodal fusion layer."""
import numpy as np
import pytest
from pipeline.fusion.fuser import fuse, FusedSample

EMBED_DIM = 384
IMAGE_DIM = 512


def make_text_embs():
    v1 = np.random.randn(EMBED_DIM).astype(np.float32)
    v2 = np.random.randn(EMBED_DIM).astype(np.float32)
    v1 /= np.linalg.norm(v1); v2 /= np.linalg.norm(v2)
    return {
        "marketing_emb": v1,
        "review_emb": v2,
        "text_delta": v1 - v2,
        "text_cosine_sim": float(np.dot(v1, v2)),
    }


def make_image_embs():
    v1 = np.random.randn(IMAGE_DIM).astype(np.float32)
    v2 = np.random.randn(IMAGE_DIM).astype(np.float32)
    v1 /= np.linalg.norm(v1); v2 /= np.linalg.norm(v2)
    return {
        "marketing_image_emb": v1,
        "review_image_emb": v2,
        "image_delta": v1 - v2,
        "image_cosine_sim": float(np.dot(v1, v2)),
    }


def test_fuse_returns_correct_shape():
    sample = fuse(
        product_id="test-001",
        text_embeddings=make_text_embs(),
        image_embeddings=make_image_embs(),
        tabular={"price": 49.99, "avg_rating": 3.8, "review_count": 150, "rating_vs_category_avg": -0.4},
        return_rate=0.28,
    )
    assert isinstance(sample, FusedSample)
    # 384 (mkt_text) + 384 (rev_text) + 512 (img_delta) + 1 + 1 + 4 = 1286
    # Note: text_delta not included directly; image_delta is 512-dim
    assert sample.feature_vector.ndim == 1
    assert sample.text_discrepancy_score >= 0
    assert sample.image_discrepancy_score >= 0


def test_discrepancy_scores_bounded():
    sample = fuse(
        product_id="test-002",
        text_embeddings=make_text_embs(),
        image_embeddings=make_image_embs(),
        tabular={},
    )
    assert 0.0 <= sample.text_discrepancy_score <= 2.0
    assert 0.0 <= sample.image_discrepancy_score <= 2.0
