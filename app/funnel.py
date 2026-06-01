from fastapi import APIRouter
from app.ingestion import events

router = APIRouter()

@router.get("/funnel")
def funnel():
    entered = len([e for e in events if e["event_type"] == "entered"])
    purchased = len([e for e in events if e["event_type"] == "purchased"])

    return {
        "entered": entered,
        "purchased": purchased
    }