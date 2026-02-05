from pydantic import BaseModel, Field
from typing import Literal

class Event(BaseModel):
    camera_id: str = Field(min_length=1, max_length=64)
    event_type: str = Field(min_length=1, max_length=64)
    timestamp: int = Field(ge=0)

class EventOut(BaseModel):
    alert: bool

