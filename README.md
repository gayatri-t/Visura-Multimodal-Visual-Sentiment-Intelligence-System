# Visura — Multimodal Visual-Sentiment Intelligence System

> An autonomous agent and dashboard for detecting visual-text discrepancies in e-commerce listings and predicting return risk before returns happen.

## What This Repo Contains

- `api/` — FastAPI backend with prediction, ingestion, feedback, metrics, and agent status routes.
- `dashboard/` — React + Tailwind dashboard showing live agent status, category metrics, drift alerts, and failure cases.
- `agent/` — autonomous agent tooling for data collection, history tracking, and confidence-based scraping.
- `data/` — persisted state for the last agent run and search history.
- `scripts/` — entrypoints for running the agent and training.

## Latest Features

- Persisted agent search history in `data/agent_history.json`.
- Current run state stored in `data/agent_status.json`.
- Dashboard sidebar with previous searches and selection of historical category runs.
- Selected-category dashboard metrics driven by `GET /metrics?category=<category>`.
- Category-specific performance, risk distribution, discrepancy scatter, drift status, and failure case explorer.
- Live source-mounted Docker Compose setup so local changes are reflected in the running API.

## Architecture Overview

```
Agent -> Pipeline -> Model -> API -> Dashboard
```

- Agent collects products and search categories.
- Pipeline generates text and image embeddings, then fuses them for inference.
- Model predicts return risk and discrepancy between text/image signals.
- API exposes metrics, predictions, ingestion, and agent state.
- Dashboard visualizes current category performance and historical runs.

## Stack
| Layer | Tech |
|---|---|
| Agent | LangGraph, Python custom tooling + scraping / collection logic |
| Embeddings | `sentence-transformers` + `open_clip` |
| Backend | FastAPI, PostgreSQL, Redis |
| Frontend | React, Recharts, TailwindCSS |
| Infra | Docker Compose |

## Run Locally

1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

2. Install dashboard dependencies:

```bash
cd dashboard
npm install
cd ..
```

3. Create environment file:

```bash
copy configs\example.env .env
```

4. Start the stack:

```bash
docker-compose up -d
```

5. Start the API (if not using the containerized service):

```bash
uvicorn api.main:app --reload
```

6. Start the frontend dashboard:

```bash
cd dashboard
npm run dev
```

## Key Endpoints

- `GET /agent/status` — current agent status and last run.
- `GET /metrics` — overall performance metrics.
- `GET /metrics?category=<category>` — metrics filtered to a specific category.
- `POST /predict` — make a prediction for a product.
- `POST /ingest` — submit new ingestion data.
- `POST /feedback` — submit ground truth feedback.

## Dashboard Behavior

- The sidebar lists previous searches from `agent_history.json`.
- Selecting a history item updates the dashboard to show that category's metrics.
- Category performance is no longer shown as a static comparison chart; it shows only the active selected category.
- The failure case explorer and drift banner reflect the selected run.

## Demo Screenshots

Below are the images used to demonstrate the dashboard flow in this repo:

![Dashboard Overview](Screenshot1.png)

![Category Detail View](Screenshot2.png)


## Notes

- The API container is configured to mount local repository files and `./data` into `/app`, ensuring updates are available immediately.
- The backend persists only simple JSON status/history state in `data/`; this can be extended later to use Redis or a database record store.

## Example Workflow

1. Run the agent for a new category.
2. The agent writes `data/agent_status.json` and appends to `data/agent_history.json`.
3. Visit the dashboard and select the latest search.
4. The dashboard queries `/metrics?category=<category>` and renders category-specific insights.

## Why This Matters

This project is built to move beyond static dashboards and demonstrate an end-to-end loop where agent-driven collection, historical search tracking, and category-aware monitoring are all surfaced in a single UI.
