from fastapi import APIRouter
from app.models import Event

router = APIRouter()

events = []

@router.post("/events/ingest")
def ingest(event: Event):
    events.append(event.dict())
    return {"message": "Event received"}