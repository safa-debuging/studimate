from fastapi import FastAPI

from .database import Base, engine

from .routers import (
    user,
    login,
    task,
    note,
    planner,
    dashboard,
    profile,
    chat
)

app = FastAPI(
    title="StudyMate AI API",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(user.router)
app.include_router(login.router)
app.include_router(task.router)
app.include_router(note.router)
app.include_router(planner.router)
app.include_router(dashboard.router)
app.include_router(profile.router)
app.include_router(chat.router)


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "StudyMate AI API Berjalan 🚀"
    }


@app.get("/health")
def health():
    return {
        "database": "Connected",
        "api": "Running"
    }