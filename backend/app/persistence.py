import logging
import sqlite3
from app.config import DB_PATH


logger = logging.getLogger("intel_query_ai.persistence")


def get_or_create_session(video_name: str) -> str:
    """Get or create a session by video name."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id FROM sessions WHERE active_video_path = ? LIMIT 1",
            (video_name,),
        )
        row = cursor.fetchone()
        if row:
            return str(row[0])

        cursor.execute("INSERT INTO sessions (active_video_path) VALUES (?)", (video_name,))
        conn.commit()
        return str(cursor.lastrowid)


def save_message(
    session_id: str, role: str, content: str, intent: str = None, confidence: float = None
) -> None:
    """Persist a chat message."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO messages (session_id, role, content, intent, confidence) VALUES (?, ?, ?, ?, ?)",
            (int(session_id), role, content, intent, confidence),
        )
        conn.commit()


def save_artifact_metadata(
    session_id: str,
    transcript_path: str = None,
    frame_index_path: str = None,
    object_json_path: str = None,
    ocr_json_path: str = None,
    graph_json_path: str = None,
) -> None:
    """Persist extracted artifact paths."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO video_artifacts (
                session_id, transcript_path, frame_index_path,
                object_json_path, ocr_json_path, graph_json_path
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                int(session_id),
                transcript_path,
                frame_index_path,
                object_json_path,
                ocr_json_path,
                graph_json_path,
            ),
        )
        conn.commit()


def save_output(session_id: str, output_type: str, file_path: str) -> None:
    """Persist generated output file reference."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO outputs (session_id, output_type, file_path) VALUES (?, ?, ?)",
            (int(session_id), output_type, file_path),
        )
        conn.commit()
