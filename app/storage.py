from datetime import UTC, datetime

from app.models import Task, TaskCreate, TaskUpdate


class InMemoryTaskStore:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def list(self) -> list[Task]:
        return list(self._tasks.values())

    def get(self, task_id: int) -> Task | None:
        return self._tasks.get(task_id)

    def create(self, data: TaskCreate) -> Task:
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
        existing = self._tasks.get(task_id)
        if existing is None:
            return None
        patch = data.model_dump(exclude_unset=True)
        updated = existing.model_copy(update=patch)
        self._tasks[task_id] = updated
        return updated

    def delete(self, task_id: int) -> bool:
        return self._tasks.pop(task_id, None) is not None


_store = InMemoryTaskStore()


def get_store() -> InMemoryTaskStore:
    return _store
