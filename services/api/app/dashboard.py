from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from .ingest import DATA_STORE
from .ai_stub import ai_insight_for
import time

router = APIRouter()

@router.get("/farms/{farm_id}/dashboard")
def get_dashboard(farm_id: str):
    points = DATA_STORE.get(farm_id, [])
    if not points:
        # return an empty but valid payload
        return {
            "farm_id": farm_id,
            "metrics": [],
            "latest": None,
            "ai_insight": {"summary": "No data yet. Start streaming sensor data.", "confidence": 0}
        }
    latest = points[-1]
    # simple aggregation: last 24h samples (for week1 just return stored)
    payload = {
        "farm_id": farm_id,
        "metrics": points,
        "latest": latest,
        "ai_insight": ai_insight_for(latest)
    }
    return payload
