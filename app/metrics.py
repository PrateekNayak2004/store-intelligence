from fastapi import APIRouter
from app.ingestion import events

router = APIRouter()

@router.get("/metrics")
def metrics():
    total_customers = len(events)

    return {
        "total_customers": total_customers,
        "avg_dwell_time": total_customers * 5
    }