from fastapi import FastAPI

from app.routers import tasks

app = FastAPI(title="Tasks API", version="0.1.0")

app.include_router(tasks.router)


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    """Liveness probe — returns a static OK payload."""
    return {"status": "ok"}
