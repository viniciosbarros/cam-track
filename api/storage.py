import sqlite3
from pathlib import Path
from typing import Dict, Any, Optional
DB_PATH = Path(__file__).parent / "events.db"

def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            camera_id TEXT NOT NULL,
            event_type TEXT NOT NULL,
            timestamp INTEGER NOT NULL,
            created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );
            """
        )
        conn.commit()
    finally:
        conn.close()


def insert_event(event: Dict[str, Any]) -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute(
            "INSERT INTO events (camera_id, event_type, timestamp) VALUES (?, ?, ?)",
            (event["camera_id"], event["event_type"], event["timestamp"]),
        )
        conn.commit()
    finally:
        conn.close()


def list_events() -> None:
    conn: sqlite3.connect(DB_PATH)
    try:
        result = conn.execute(
            "SELECT camera_id, event_type, timestamp FROM events LIMIT 10 order by DESC"
        )
        conn.commit()
    finally:
        conn.close()
    
    return result
