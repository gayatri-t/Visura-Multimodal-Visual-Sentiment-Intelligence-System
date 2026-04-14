"""
POST /predict
-------------
Accepts product text + image URL.
Runs pipeline (embed → fuse) → model inference.
Returns: predicted return rate + discrepancy scores + confidence.
"""
from fastapi import APIRouter, HTTPException
from api.schemas.predict import PredictRequest, PredictResponse

router = APIRouter()


@router.post("/", response_model=PredictResponse)
async def predict(req: PredictRequest):
    """
    Full inference pipeline:
      1. Embed marketing text + review text → text discrepancy score
      2. Download + embed marketing image vs review images → image discrepancy score
      3. Fuse → XGBoost prediction
      4. Store prediction record with confidence for agent feedback loop
    """
    # TODO: wire to pipeline + model registry
    return PredictResponse(
        product_id=req.product_id,
        predicted_return_rate=0.32,
        text_discrepancy_score=0.41,
        image_discrepancy_score=0.67,
        confidence=0.78,
        risk_tier="medium",            # "low" | "medium" | "high"
        explanation="Strong visual discrepancy: marketing image shows vibrant colors, "
                    "review images show muted tones. Text sentiment mismatch detected.",
    )
