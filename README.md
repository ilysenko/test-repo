# Tasks API

Небольшое FastAPI-приложение, которое используется как песочница для тестирования бота-ревьюера: к репозиторию открываются "хорошие" и "плохие" pull request-ы, а бот их комментирует.

## Стек

- Python 3.11+
- FastAPI / Uvicorn
- Pydantic v2
- Pytest + httpx (тесты через `TestClient`)
- Ruff (линт + формат)

Хранилище — in-memory, БД нет.

## Структура проекта

```
app/
├── main.py          # создание FastAPI app, подключение роутера, /health
├── models.py        # Pydantic-схемы Task / TaskCreate / TaskUpdate
├── storage.py       # InMemoryTaskStore + DI-провайдер get_store()
└── routers/
    └── tasks.py     # CRUD-эндпоинты под /tasks
tests/
├── conftest.py      # фикстура client с чистым store на каждый тест
└── test_tasks.py    # CRUD happy paths + 404 / 422
```

## Установка

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Запуск

```bash
uvicorn app.main:app --reload
```

- Swagger UI: http://localhost:8000/docs
- Healthcheck: http://localhost:8000/health

## Эндпоинты

| Метод  | Путь            | Назначение           |
|--------|-----------------|----------------------|
| GET    | `/health`       | Healthcheck          |
| GET    | `/tasks`        | Список всех задач    |
| POST   | `/tasks`        | Создать задачу       |
| GET    | `/tasks/{id}`   | Получить по id       |
| PUT    | `/tasks/{id}`   | Полное обновление    |
| PATCH  | `/tasks/{id}`   | Частичное обновление |
| DELETE | `/tasks/{id}`   | Удалить              |

Пример:

```bash
curl -X POST http://localhost:8000/tasks \
  -H 'Content-Type: application/json' \
  -d '{"title": "buy milk"}'
```

## Тесты и линт

```bash
pytest
ruff check .
ruff format --check .
```

## CI

GitHub Actions (`.github/workflows/ci.yml`) на каждый push в `main` и каждый pull request гоняет:

1. `ruff check .`
2. `ruff format --check .`
3. `pytest -q`
