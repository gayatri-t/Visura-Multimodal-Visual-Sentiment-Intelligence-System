from pydantic import BaseModel
from typing import Optional


class PredictRequest(BaseModel):
    product_id: str
    title: str
    description: str
    marketing_image_url: str
    review_texts: list[str]
    review_image_urls: list[str] = []
    price: float
    avg_rating: float
    review_count: int
    category: str


class PredictResponse(BaseModel):
    product_id: str
    predicted_return_rate: float          # 0–1
    text_discrepancy_score: float         # 0–1; higher = bigger text mismatch
    image_discrepancy_score: float        # 0–1; higher = bigger visual mismatch
    confidence: float                     # model confidence
    risk_tier: str                        # "low" | "medium" | "high"
    explanation: str                      # human-readable LLM summary
