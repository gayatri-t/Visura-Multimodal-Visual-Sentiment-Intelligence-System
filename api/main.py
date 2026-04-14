"""
Visura FastAPI Application
--------------------------
Production-grade REST API with async endpoints.

Endpoints:
  POST /predict          — predict return rate for a product
  POST /ingest           — submit raw product data for pipeline processing
  POST /feedback         — submit ground-truth return rates (closes learning loop)
  GET  /metrics          — model performance metrics + drift status
  GET  /agent/status     — agent state, last run, collection history
  GET  /predictions      — paginated prediction history
  GET  /health           — liveness probe
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routers import predict, ingest, feedback, metrics, agent

app = FastAPI(
    title="Visura API",
    description="Multimodal Visual-Sentiment Intelligence for E-commerce",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Allow all for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(predict.router, prefix="/predict", tags=["Inference"])
app.include_router(ingest.router, prefix="/ingest", tags=["Data Ingestion"])
app.include_router(feedback.router, prefix="/feedback", tags=["Feedback Loop"])
app.include_router(metrics.router, prefix="/metrics", tags=["Monitoring"])
app.include_router(agent.router, prefix="/agent", tags=["Agent"])


@app.get("/health")
async def health():
    return {"status": "ok", "service": "visura"}
