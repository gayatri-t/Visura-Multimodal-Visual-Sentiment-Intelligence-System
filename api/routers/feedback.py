"""
POST /feedback
--------------
Submits ground-truth return rates for previously predicted products.
This is the LEARNING LOOP closure — real return data from the retailer
flows back to update training labels and trigger retraining.
"""
from fastapi import APIRouter
from api.schemas.feedback import FeedbackRequest, FeedbackResponse

router = APIRouter()


@router.post("/", response_model=FeedbackResponse)
async def submit_feedback(req: FeedbackRequest):
    """
    Stores true return rate against predicted record.
    Triggers retraining job if drift threshold exceeded.
    """
    # TODO: update DB, check if retraining should fire
    return FeedbackResponse(
        accepted_count=len(req.feedback_items),
        retraining_triggered=False,
    )
