from pydantic import BaseModel


class RawProduct(BaseModel):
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
    return_rate: float | None = None   # if known (labeled data)


class IngestRequest(BaseModel):
    products: list[RawProduct]
    source: str = "manual"              # "agent" | "manual" | "scheduled"


class IngestResponse(BaseModel):
    job_ids: list[str]
    queued_count: int
