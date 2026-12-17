"""Small SQLite knowledge store for FUSION AI Knowledge Desktop Lite."""
from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Iterable


class KnowledgeStore:
    def __init__(self, database_path: Path):
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self) -> None:
        with self._connect() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS facts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    source TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)
            try:
                db.execute("""
                    CREATE VIRTUAL TABLE IF NOT EXISTS facts_fts
                    USING fts5(title, content, source, content='facts', content_rowid='id')
                """)
                db.executescript("""
                    CREATE TRIGGER IF NOT EXISTS facts_ai AFTER INSERT ON facts BEGIN
                        INSERT INTO facts_fts(rowid, title, content, source)
                        VALUES (new.id, new.title, new.content, new.source);
                    END;
                    CREATE TRIGGER IF NOT EXISTS facts_ad AFTER DELETE ON facts BEGIN
                        INSERT INTO facts_fts(facts_fts, rowid, title, content, source)
                        VALUES ('delete', old.id, old.title, old.content, old.source);
                    END;
                    CREATE TRIGGER IF NOT EXISTS facts_au AFTER UPDATE ON facts BEGIN
                        INSERT INTO facts_fts(facts_fts, rowid, title, content, source)
                        VALUES ('delete', old.id, old.title, old.content, old.source);
                        INSERT INTO facts_fts(rowid, title, content, source)
                        VALUES (new.id, new.title, new.content, new.source);
                    END;
                """)
            except sqlite3.OperationalError:
                # Some Python builds ship SQLite without FTS5; LIKE search remains available.
                pass

    def add_fact(self, title: str, content: str, source: str = "") -> int:
        title, content = title.strip(), content.strip()
        if not title or not content:
            raise ValueError("Title and content are required.")
        with self._connect() as db:
            cursor = db.execute(
                "INSERT INTO facts(title, content, source) VALUES (?, ?, ?)",
                (title, content, source.strip()),
            )
            return int(cursor.lastrowid)

    def search(self, query: str, limit: int = 50) -> list[dict]:
        query = query.strip()
        if not query:
            return self.recent(limit)
        with self._connect() as db:
            try:
                terms = " AND ".join('"' + part.replace('"', '""') + '"' for part in query.split())
                rows = db.execute("""
                    SELECT facts.id, facts.title, facts.content, facts.source, facts.created_at
                    FROM facts_fts JOIN facts ON facts.id = facts_fts.rowid
                    WHERE facts_fts MATCH ? ORDER BY rank LIMIT ?
                """, (terms, limit)).fetchall()
            except sqlite3.OperationalError:
                rows = db.execute("""
                    SELECT id, title, content, source, created_at FROM facts
                    WHERE title LIKE ? OR content LIKE ? OR source LIKE ?
                    ORDER BY id DESC LIMIT ?
                """, (f"%{query}%", f"%{query}%", f"%{query}%", limit)).fetchall()
            return [dict(row) for row in rows]

    def recent(self, limit: int = 50) -> list[dict]:
        with self._connect() as db:
            rows = db.execute("""
                SELECT id, title, content, source, created_at
                FROM facts ORDER BY id DESC LIMIT ?
            """, (limit,)).fetchall()
            return [dict(row) for row in rows]

    def count(self) -> int:
        with self._connect() as db:
            return int(db.execute("SELECT COUNT(*) FROM facts").fetchone()[0])
