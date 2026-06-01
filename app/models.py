from pydantic import BaseModel

class Event(BaseModel):
    camera_id: str
    event_type: str
    timestamp: str