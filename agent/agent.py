"""
Core Agent — LangGraph StateGraph.

State machine:
    IDLE → PLAN → COLLECT → PROCESS → EVALUATE → (ADAPT | DONE)

The ADAPT edge fires when categories fall below AGENT_CONFIDENCE_THRESHOLD,
sending the agent back to COLLECT with a targeted query.

LLM backend: Groq (free tier) — llama-3.1-70b-versatile
Data source:  HuggingFace Amazon Reviews dataset (free, no API key needed)
"""
from __future__ import annotations
import os
import json
import structlog
from typing import TypedDict, Annotated, Sequence
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

from agent.tools.scraper import scrape_product_listings
from agent.tools.confidence_checker import get_low_confidence_categories

logger = structlog.get_logger()

CONFIDENCE_THRESHOLD = float(os.getenv("AGENT_CONFIDENCE_THRESHOLD", 0.55))
MAX_PER_RUN = int(os.getenv("AGENT_MAX_COLLECT_PER_RUN", 200))

# Groq is free — get key at console.groq.com
_llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.2,
    api_key=os.getenv("GROQ_API_KEY"),
)


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], "conversation history"]
    category: str
    target_count: int                      # how many products to collect this cycle
    focus_subcategories: list[str]         # refined subcategories from plan_node
    collected_ids: list[str]
    low_confidence_categories: list[str]
    iteration: int
    done: bool


def plan_node(state: AgentState) -> AgentState:
    """
    Groq LLM decides the collection strategy for the current category.

    If this is an ADAPT cycle (iteration > 0), the prompt includes which
    subcategories had low confidence so the LLM can sharpen the focus.

    Returns updated state with:
      - target_count: how many products to collect
      - focus_subcategories: list of refined search terms
    """
    is_adapt_cycle = state["iteration"] > 0
    low = state.get("low_confidence_categories", [])

    if is_adapt_cycle:
        prompt = f"""You are a data collection strategist for an e-commerce return-rate prediction system.

The model has LOW CONFIDENCE for these product subcategories: {low}
Parent category: {state['category']}
This is re-collection cycle #{state['iteration']}.

Your job: identify 3-5 specific subcategory search terms that would surface diverse, 
representative products for the weak subcategories above.

Respond ONLY with a JSON object, no markdown, no explanation:
{{"target_count": <int between 100-300>, "focus_subcategories": ["term1", "term2", ...]}}"""
    else:
        prompt = f"""You are a data collection strategist for an e-commerce return-rate prediction system.

Category to collect: "{state['category']}"
Goal: gather diverse product listings that span the full quality/price range 
so the model can learn visual-textual discrepancy patterns.

Respond ONLY with a JSON object, no markdown, no explanation:
{{"target_count": <int between 100-{MAX_PER_RUN}>, "focus_subcategories": ["term1", "term2", ...]}}"""

    logger.info("plan_node", category=state["category"], iteration=state["iteration"])
    response = _llm.invoke([HumanMessage(content=prompt)])

    try:
        plan = json.loads(response.content)
    except json.JSONDecodeError:
        # Graceful fallback if LLM adds prose around the JSON
        import re
        match = re.search(r'\{.*\}', response.content, re.DOTALL)
        plan = json.loads(match.group()) if match else {}

    return {
        **state,
        "target_count": plan.get("target_count", 150),
        "focus_subcategories": plan.get("focus_subcategories", [state["category"]]),
        "messages": list(state["messages"]) + [
            HumanMessage(content=prompt),
            AIMessage(content=response.content),
        ],
    }


def collect_node(state: AgentState) -> AgentState:
    """
    Loads products from the HuggingFace Amazon Reviews dataset.
    Uses focus_subcategories from plan_node to filter relevant items.
    """
    logger.info("collect_node", subcategories=state["focus_subcategories"],
                target=state["target_count"])

    all_listings = []
    per_subcat = max(1, state["target_count"] // len(state["focus_subcategories"]))

    for subcat in state["focus_subcategories"]:
        listings = scrape_product_listings(
            category=subcat,
            max_results=per_subcat,
            mode=os.getenv("VISURA_COLLECT_MODE", "huggingface"),            # uses HF dataset loader
        )
        all_listings.extend(listings)

    new_ids = [l.product_id for l in all_listings]
    logger.info("collect_node.done", collected=len(new_ids))

    return {
        **state,
        "collected_ids": list(state["collected_ids"]) + new_ids,
        "iteration": state["iteration"] + 1,
    }


def process_node(state: AgentState) -> AgentState:
    """
    Triggers the pipeline layer to embed + fuse newly collected samples.
    In production: publishes job IDs to Redis queue, blocks on completion.
    """
    logger.info("process_node", ids_to_process=len(state["collected_ids"]))
    # TODO: enqueue pipeline jobs via Redis and await completion
    # from pipeline.text.embedder import TextEmbedder
    # from pipeline.image.embedder import ImageEmbedder
    # from pipeline.fusion.fuser import fuse
    return state


def evaluate_node(state: AgentState) -> AgentState:
    """Queries model layer for per-category confidence scores."""
    low = get_low_confidence_categories(threshold=CONFIDENCE_THRESHOLD)
    logger.info("evaluate_node", low_confidence=low)
    return {**state, "low_confidence_categories": low}


def should_adapt(state: AgentState) -> str:
    """Conditional edge: loop back to collect if weak categories remain."""
    if state["low_confidence_categories"] and state["iteration"] < 3:
        logger.info("should_adapt → collect", iteration=state["iteration"])
        return "collect"
    logger.info("should_adapt → done")
    return "done"


def build_agent() -> StateGraph:
    graph = StateGraph(AgentState)
    graph.add_node("plan", plan_node)
    graph.add_node("collect", collect_node)
    graph.add_node("process", process_node)
    graph.add_node("evaluate", evaluate_node)
    graph.set_entry_point("plan")
    graph.add_edge("plan", "collect")
    graph.add_edge("collect", "process")
    graph.add_edge("process", "evaluate")
    graph.add_conditional_edges(
        "evaluate", should_adapt, {"collect": "collect", "done": END}
    )
    return graph.compile()
