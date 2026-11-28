#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "fastapi>=0.115.0",
#     "uvicorn>=0.32.0",
# ]
# ///
"""RESTful Todo API built with FastAPI, Pydantic v2, and SQLite3."""

import sqlite3
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

APP_DIR = Path(__file__).resolve().parent
DB_PATH = APP_DIR / "todos.db"


class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, examples=["Learn FastAPI"])
    description: str = Field(default="", max_length=1000)


class TodoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    completed: bool | None = None


class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                completed INTEGER NOT NULL DEFAULT 0
            )
            """
        )


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    init_db()
    yield


app = FastAPI(
    title="PythonExamples — Todo REST API",
    description="Educational CRUD REST API built with FastAPI and SQLite3.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/todos", response_model=list[TodoResponse])
def list_todos(completed: bool | None = None) -> list[TodoResponse]:
    with get_connection() as conn:
        if completed is None:
            rows = conn.execute("SELECT * FROM todos ORDER BY id DESC").fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM todos WHERE completed = ? ORDER BY id DESC",
                (int(completed),),
            ).fetchall()
    return [
        TodoResponse(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            completed=bool(row["completed"]),
        )
        for row in rows
    ]


@app.post("/todos", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(payload: TodoCreate) -> TodoResponse:
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO todos (title, description, completed) VALUES (?, ?, 0)",
            (payload.title, payload.description),
        )
        todo_id = cursor.lastrowid
    return TodoResponse(
        id=int(todo_id),
        title=payload.title,
        description=payload.description,
        completed=False,
    )


@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int) -> TodoResponse:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return TodoResponse(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        completed=bool(row["completed"]),
    )


@app.patch("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, payload: TodoUpdate) -> TodoResponse:
    existing = get_todo(todo_id)
    new_title = payload.title if payload.title is not None else existing.title
    new_desc = payload.description if payload.description is not None else existing.description
    new_done = payload.completed if payload.completed is not None else existing.completed

    with get_connection() as conn:
        conn.execute(
            "UPDATE todos SET title = ?, description = ?, completed = ? WHERE id = ?",
            (new_title, new_desc, int(new_done), todo_id),
        )
    return TodoResponse(id=todo_id, title=new_title, description=new_desc, completed=new_done)


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int) -> None:
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")


def main() -> None:
    uvicorn.run(app, host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
