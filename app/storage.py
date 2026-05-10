"""Thread-safe in-memory storage for Task records."""

from datetime import UTC, datetime
from threading import Lock

from app.models import Task, TaskCreate, TaskUpdate


class InMemoryTaskStore:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1
        self._lock = Lock()

    def list(self) -> list[Task]:
        with self._lock:
            return list(self._tasks.values())

    def get(self, task_id: int) -> Task | None:
        with self._lock:
            return self._tasks.get(task_id)

    def create(self, data: TaskCreate) -> Task:
        with self._lock:
            task = Task(
                id=self._next_id,
                title=data.title,
                description=data.description,
                done=data.done,
                created_at=datetime.now(UTC),
            )
            self._tasks[self._next_id] = task
            self._next_id += 1
            return task

    def replace(self, task_id: int, data: TaskCreate) -> Task | None:
        with self._lock:
            existing = self._tasks.get(task_id)
            if existing is None:
                return None
            updated = Task(
                id=existing.id,
                title=data.title,
                description=data.description,
                done=data.done,
                created_at=existing.created_at,
            )
            self._tasks[task_id] = updated
            return updated

    def update(self, task_id: int, data: TaskUpdate) -> Task | None:
        with self._lock:
            existing = self._tasks.get(task_id)
            if existing is None:
                return None
            patch = data.model_dump(exclude_unset=True)
            updated = existing.model_copy(update=patch)
            self._tasks[task_id] = updated
            return updated

    def delete(self, task_id: int) -> bool:
        with self._lock:
            return self._tasks.pop(task_id, None) is not None


_store = InMemoryTaskStore()


def get_store() -> InMemoryTaskStore:
    return _store
