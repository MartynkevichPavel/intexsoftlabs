# Задача 21: Платформа пет-проектов студентов (Docker/Compose)

**Студент:** Мартынкевич П.А.

## Постановка задачи

API проектов + PostgreSQL. Compose: `api` и `db`. Создать проект, список по тегу, поиск по названию. Проброс портов только необходимых.

## Структура проекта
lab7/
├── README.md
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .gitignore
├── requirements.txt
└── app/
├── init.py
└── main.py

text

## Сервисы

| Сервис | Образ / сборка | Порт | Назначение |
|--------|----------------|------|------------|
| `api` | сборка из `Dockerfile` | `8000` (наружу) | FastAPI-приложение |
| `db` | `postgres:16-alpine` | не проброшен | PostgreSQL, данные в томе `postgres_data` |

- **Сеть:** `appnet` (bridge) — `api` и `db` общаются по именам сервисов (`db:5432`).
- **Том:** `postgres_data` — данные БД сохраняются между перезапусками.
- **Зависимость:** `api` стартует после `db` (`depends_on` + `healthcheck`).

## Запуск

```bash
cd lab7
cp .env.example .env
docker compose up --build -d
