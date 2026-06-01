from fastapi import APIRouter
from app.ingestion import events

router = APIRouter()

@router.get("/anomalies")
def anomalies():
    anomalies = []

    for e in events:
        if e["event_type"] == "unknown":
            anomalies.append(e)

    return {
        "anomalies": anomalies
    }