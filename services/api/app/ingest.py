from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import time

router = APIRouter()

# In-memory store for Week-1
DATA_STORE = {}  # farm_id -> list of points

class SensorPayload(BaseModel):
    farm_id: str
    timestamp: int
    soil_moisture: float
    ph: float
    temperature: float

@router.post("/")
def ingest(payload: SensorPayload):
    points = DATA_STORE.setdefault(payload.farm_id, [])
    points.append({
        "timestamp": payload.timestamp,
        "soil_moisture": payload.soil_moisture,
        "ph": payload.ph,
        "temperature": payload.temperature
    })
    # keep only last 500 points per farm for memory safety
    if len(points) > 500:
        DATA_STORE[payload.farm_id] = points[-500:]
    return {"status":"ok", "stored": len(DATA_STORE[payload.farm_id])}
