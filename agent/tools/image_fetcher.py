"""
Tool: fetch_product_images
---------------------------
Downloads marketing images (retailer photos) + review images (customer photos).
The discrepancy between these two image sets is a core predictive signal.

Stores to data/raw/images/ with content-hash filenames for deduplication.
"""
from __future__ import annotations
from pathlib import Path
import hashlib

RAW_IMAGE_DIR = Path("data/raw/images")


def fetch_product_images(
    product_id: str,
    marketing_url: str,
    review_image_urls: list[str],
) -> dict[str, list[Path]]:
    """Downloads all images for a product. Returns {marketing: [...], review: [...]}."""
    RAW_IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    return {
        "marketing": [_download(marketing_url, product_id, "mkt")],
        "review": [_download(url, product_id, f"rev_{i}") for i, url in enumerate(review_image_urls)],
    }


def _download(url: str, product_id: str, tag: str) -> Path:
    content_hash = hashlib.md5(url.encode()).hexdigest()[:8]
    dest = RAW_IMAGE_DIR / f"{product_id}_{tag}_{content_hash}.jpg"
    # TODO: async httpx download with retry + timeout
    return dest
