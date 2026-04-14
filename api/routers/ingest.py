"""
POST /ingest
------------
Accepts a batch of raw product listings.
Queues them for async pipeline processing via Redis task queue.
"""
from fastapi import APIRouter, BackgroundTasks
from api.schemas.ingest import IngestRequest, IngestResponse

router = APIRouter()


@router.post("/", response_model=IngestResponse)
async def ingest(req: IngestRequest, background_tasks: BackgroundTasks):
    """
    Validates product batch, enqueues pipeline jobs, returns job IDs.
    Frontend polls /ingest/{job_id}/status for progress.
    """
    # TODO: enqueue to Redis + return job IDs
    return IngestResponse(job_ids=["job_abc123"], queued_count=len(req.products))
