import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Event, EventOut
from storage import init_db, insert_event

ALERT_TYPES = {
    "queda",
    "inatividade_prolongada",
    "movimento_zona1",
    "movimento_zona2",
    "movimento_zona3",
    "iluminacao_inativa",
    "iluminacao_ativa",
    "normal"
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

@app.get("/v1/history", response_model=Event)
def get_history() -> Event:

    response = list_events(payload.model_dump())
    logger.info(
        "history_request_received last timestamp=%s",
        payload.timestamp
    )
    return Event(response=response)