"""
Image Embedder
--------------
Embeds product images using OpenCLIP (ViT-B/32).

Two image inputs per product:
  1. marketing_image: polished retailer photo
  2. review_images:   customer-uploaded photos (averaged)

The visual distance between these is Feature #2 for the model.
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
from PIL import Image
import open_clip


class ImageEmbedder:
    def __init__(self, model_name: str = "ViT-B-32", pretrained: str = "openai"):
        self.model, _, self.preprocess = open_clip.create_model_and_transforms(
            model_name, pretrained=pretrained
        )
        self.model.eval()

    def embed_path(self, image_path: Path) -> np.ndarray:
        """Returns (512,) L2-normalized CLIP embedding for a single image."""
        import torch
        img = self.preprocess(Image.open(image_path).convert("RGB")).unsqueeze(0)
        with torch.no_grad():
            emb = self.model.encode_image(img).squeeze().numpy()
        return emb / np.linalg.norm(emb)

    def embed_pair(
        self,
        marketing_path: Path,
        review_paths: list[Path],
    ) -> dict[str, np.ndarray]:
        """Embeds both image sets and computes visual discrepancy delta."""
        mkt_emb = self.embed_path(marketing_path)
        rev_embs = np.stack([self.embed_path(p) for p in review_paths])
        avg_rev_emb = rev_embs.mean(axis=0)
        avg_rev_emb /= np.linalg.norm(avg_rev_emb)
        delta = mkt_emb - avg_rev_emb
        return {
            "marketing_image_emb": mkt_emb,
            "review_image_emb": avg_rev_emb,
            "image_delta": delta,
            "image_cosine_sim": float(np.dot(mkt_emb, avg_rev_emb)),
        }
