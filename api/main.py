import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Event, EventOut, EventStored
from storage import init_db, insert_event, list_events

ALERT_TYPES = {
    "queda",
    "inatividade_prolongada",
}

logger = logging.getLogger("CAM-TRACK")
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler("events.log")
file_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
logger.addHandler(file_handler)

app = FastAPI(title="cam-track - event API", version="0.0.1")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup() -> None:
    init_db()
    logger.info("API started")

@app.post("/v1/event", response_model=EventOut)
def post_event(payload: Event) -> EventOut:
    insert_event(payload.model_dump())

    alert = payload.event_type in ALERT_TYPES
    logger.info(
        "event_received camera_id=%s event_type=%s timestamp=%s alert=%s",
        payload.camera_id,
        payload.event_type,
        payload.timestamp,
        alert,
    )
    return EventOut(alert=alert)

@app.get("/v1/history", response_model=list[EventStored])
def get_history(limit: int = 10, offset: int = 0, camera_id: str | None = None) -> list[EventStored]:
    events = list_events(limit=limit, offset=offset, camera_id=camera_id)
    logger.info("history_request_received limit=%s offset=%s camera_id=%s", limit, offset, camera_id)
    return [EventStored(**e) for e in events]
