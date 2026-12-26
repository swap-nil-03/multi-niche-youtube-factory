import sqlite3
from pathlib import Path
from app.config import settings

def _connect():
    path = Path(settings.sqlite_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with _connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS ideas (
            id INTEGER PRIMARY KEY AUTOINCREMENT, topic TEXT NOT NULL, niche TEXT NOT NULL,
            language TEXT NOT NULL, format TEXT NOT NULL, audience TEXT NOT NULL,
            score REAL, status TEXT NOT NULL DEFAULT 'idea', created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS scripts (
            id INTEGER PRIMARY KEY AUTOINCREMENT, idea_id INTEGER, topic TEXT NOT NULL,
            niche TEXT NOT NULL, language TEXT NOT NULL, format TEXT NOT NULL,
            body TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'draft',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

def save_idea(data: dict, score: float | None = None) -> int:
    with _connect() as db:
        cur = db.execute("INSERT INTO ideas(topic,niche,language,format,audience,score) VALUES(?,?,?,?,?,?)",
            (data["topic"], data["niche"], data["language"], data["format"], data["audience"], score))
        return int(cur.lastrowid)

def list_ideas(limit: int = 50) -> list[dict]:
    with _connect() as db:
        return [dict(r) for r in db.execute("SELECT * FROM ideas ORDER BY id DESC LIMIT ?", (limit,)).fetchall()]

def save_script(data: dict) -> int:
    with _connect() as db:
        cur = db.execute("INSERT INTO scripts(idea_id,topic,niche,language,format,body) VALUES(?,?,?,?,?,?)",
            (data.get("idea_id"), data["topic"], data["niche"], data["language"], data["format"], data["body"]))
        return int(cur.lastrowid)

def list_scripts(limit: int = 50) -> list[dict]:
    with _connect() as db:
        return [dict(r) for r in db.execute("SELECT * FROM scripts ORDER BY id DESC LIMIT ?", (limit,)).fetchall()]
