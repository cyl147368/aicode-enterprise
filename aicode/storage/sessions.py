from __future__ import annotations

import sqlite3
from contextlib import closing
from pathlib import Path
from uuid import uuid4


class SessionStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def create_session(self, project_path: str, title: str) -> str:
        session_id = uuid4().hex
        with closing(self._connect()) as db:
            db.execute(
                "insert into sessions(id, project_path, title) values (?, ?, ?)",
                (session_id, project_path, title),
            )
        return session_id

    def add_message(self, session_id: str, role: str, content: str) -> None:
        with closing(self._connect()) as db:
            db.execute(
                "insert into messages(session_id, role, content) values (?, ?, ?)",
                (session_id, role, content),
            )

    def list_messages(self, session_id: str) -> list[dict[str, str]]:
        with closing(self._connect()) as db:
            rows = db.execute(
                "select role, content from messages where session_id = ? order by id",
                (session_id,),
            ).fetchall()
        return [{"role": row[0], "content": row[1]} for row in rows]

    def list_sessions(self) -> list[dict[str, str]]:
        with closing(self._connect()) as db:
            rows = db.execute("select id, project_path, title, created_at from sessions order by created_at desc").fetchall()
        return [
            {"id": row[0], "project_path": row[1], "title": row[2], "created_at": row[3]}
            for row in rows
        ]

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.isolation_level = None
        return connection

    def _init_db(self) -> None:
        with closing(self._connect()) as db:
            db.execute(
                """
                create table if not exists sessions(
                    id text primary key,
                    project_path text not null,
                    title text not null,
                    created_at text not null default current_timestamp
                )
                """
            )
            db.execute(
                """
                create table if not exists messages(
                    id integer primary key autoincrement,
                    session_id text not null,
                    role text not null,
                    content text not null,
                    created_at text not null default current_timestamp,
                    foreign key(session_id) references sessions(id)
                )
                """
            )
