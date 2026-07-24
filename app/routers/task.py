from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


# ==========================
# CREATE TASK
# ==========================
@router.post("/", response_model=schemas.TaskResponse)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    new_task = models.Task(
        title=task.title,
        description=task.description,
        completed=False,
        owner_id=1
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# ==========================
# GET ALL TASK
# ==========================
@router.get("/", response_model=list[schemas.TaskResponse])
def get_tasks(db: Session = Depends(get_db)):

    tasks = db.query(models.Task).all()

    return tasks


# ==========================
# GET TASK BY ID
# ==========================
@router.get("/{id}", response_model=schemas.TaskResponse)
def get_task(
    id: int,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task tidak ditemukan"
        )

    return task


# ==========================
# UPDATE TASK
# ==========================
@router.put("/{id}", response_model=schemas.TaskResponse)
def update_task(
    id: int,
    data: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task tidak ditemukan"
        )

    task.title = data.title
    task.description = data.description

    db.commit()
    db.refresh(task)

    return task


# ==========================
# DELETE TASK
# ==========================
@router.delete("/{id}")
def delete_task(
    id: int,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task tidak ditemukan"
        )

    db.delete(task)
    db.commit()

    return {
        "message": "Task berhasil dihapus"
    }