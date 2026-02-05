import sqlite3
from pathlib import Path
from typing import Dict, Any, List, Optional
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


def list_events(limit: int = 10, offset: int = 0, camera_id: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.row_factory = sqlite3.Row

        if camera_id:
            rows = conn.execute(
                """
                SELECT camera_id, event_type, timestamp, created_at
                FROM events
                WHERE camera_id = ?
                ORDER BY timestamp DESC
                LIMIT ? OFFSET ?
                """,
                (camera_id, limit, offset),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT camera_id, event_type, timestamp, created_at
                FROM events
                ORDER BY timestamp DESC
                LIMIT ? OFFSET ?
                """,
                (limit, offset),
            ).fetchall()

        return [dict(r) for r in rows]
    finally:
        conn.close()
