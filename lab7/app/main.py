"""API платформы пет-проектов студентов.

Функции (по варианту 21):
- создать пет-проект (title, description, tags);
- список проектов с фильтром по тегу;
- поиск по названию;
- healthcheck для проверки работоспособности.

Хранение: PostgreSQL (таблица projects).
"""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from typing import List, Optional

import psycopg
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field


# ---------- Модели ----------

class ProjectIn(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(default="", max_length=2000)
    tags: List[str] = Field(default_factory=list)


class ProjectOut(BaseModel):
    id: int
    title: str
    description: str
    tags: List[str]


# ---------- Подключение к БД ----------

def db_dsn() -> str:
    return (
        f"host={os.getenv('POSTGRES_HOST', 'db')} "
        f"port={os.getenv('POSTGRES_PORT', '5432')} "
        f"user={os.getenv('POSTGRES_USER', 'app')} "
        f"password={os.getenv('POSTGRES_PASSWORD', 'app')} "
        f"dbname={os.getenv('POSTGRES_DB', 'appdb')}"
    )


def init_db() -> None:
    with psycopg.connect(db_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS projects (
                    id SERIAL PRIMARY KEY,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    tags TEXT[] NOT NULL DEFAULT '{}'
                );
                """
            )
        conn.commit()


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Pet Projects Platform", version="1.0.0", lifespan=lifespan)


# ---------- Эндпоинты ----------

@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/projects", response_model=ProjectOut, status_code=201)
def create_project(payload: ProjectIn) -> ProjectOut:
    with psycopg.connect(db_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO projects (title, description, tags) "
                "VALUES (%s, %s, %s) RETURNING id, title, description, tags",
                (payload.title, payload.description, payload.tags),
            )
            row = cur.fetchone()
        conn.commit()
    return ProjectOut(id=row[0], title=row[1], description=row[2], tags=row[3])


@app.get("/projects", response_model=List[ProjectOut])
def list_projects(
    tag: Optional[str] = Query(default=None, description="Фильтр по тегу"),
    q: Optional[str] = Query(default=None, description="Поиск по названию"),
) -> List[ProjectOut]:
    sql = "SELECT id, title, description, tags FROM projects WHERE TRUE"
    params: list = []
    if tag:
        sql += " AND %s = ANY(tags)"
        params.append(tag)
    if q:
        sql += " AND title ILIKE %s"
        params.append(f"%{q}%")
    sql += " ORDER BY id"

    with psycopg.connect(db_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
    return [ProjectOut(id=r[0], title=r[1], description=r[2], tags=r[3]) for r in rows]


@app.get("/projects/{project_id}", response_model=ProjectOut)
def get_project(project_id: int) -> ProjectOut:
    with psycopg.connect(db_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, title, description, tags FROM projects WHERE id = %s",
                (project_id,),
            )
            row = cur.fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="project not found")
    return ProjectOut(id=row[0], title=row[1], description=row[2], tags=row[3])