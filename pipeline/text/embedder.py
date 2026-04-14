"""
Text Embedder
-------------
Embeds product descriptions and review text using Sentence-BERT.

Two text inputs per product:
  1. marketing_text: title + description (retailer's framing)
  2. review_text:    concatenated customer reviews (reality)

The semantic distance between these two is Feature #1 for the model.
"""
from __future__ import annotations
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"   # fast, 384-dim; swap for mpnet for accuracy


class TextEmbedder:
    def __init__(self, model_name: str = MODEL_NAME):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts: list[str]) -> np.ndarray:
        """Returns (N, 384) float32 embedding matrix."""
        return self.model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)

    def embed_pair(self, marketing_text: str, review_text: str) -> dict[str, np.ndarray]:
        """Embeds both texts and computes cosine delta vector."""
        embs = self.embed([marketing_text, review_text])
        marketing_emb, review_emb = embs[0], embs[1]
        delta = marketing_emb - review_emb          # directional discrepancy signal
        return {
            "marketing_emb": marketing_emb,
            "review_emb": review_emb,
            "text_delta": delta,
            "text_cosine_sim": float(np.dot(marketing_emb, review_emb)),
        }
