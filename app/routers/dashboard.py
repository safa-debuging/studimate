from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/")
def dashboard(db: Session = Depends(get_db)):

    total_users = db.query(models.User).count()

    total_tasks = db.query(models.Task).count()

    completed_tasks = db.query(models.Task).filter(
        models.Task.completed == True
    ).count()

    pending_tasks = db.query(models.Task).filter(
        models.Task.completed == False
    ).count()

    total_notes = db.query(models.Note).count()

    total_planners = db.query(models.Planner).count()

    return {
        "total_users": total_users,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "total_notes": total_notes,
        "total_planners": total_planners
    }