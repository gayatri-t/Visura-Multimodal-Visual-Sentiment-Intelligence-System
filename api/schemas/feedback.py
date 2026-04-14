from pydantic import BaseModel


class FeedbackItem(BaseModel):
    product_id: str
    true_return_rate: float
    period_days: int = 30     # return window the rate was measured over


class FeedbackRequest(BaseModel):
    feedback_items: list[FeedbackItem]


class FeedbackResponse(BaseModel):
    accepted_count: int
    retraining_triggered: bool
