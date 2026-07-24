from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/planner",
    tags=["Study Planner"]
)


@router.post("/", response_model=schemas.PlannerResponse)
def create_planner(
    planner: schemas.PlannerCreate,
    db: Session = Depends(get_db)
):

    new_data = models.Planner(
        subject=planner.subject,
        schedule=planner.schedule,
        owner_id=1
    )

    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return new_data


@router.get("/", response_model=list[schemas.PlannerResponse])
def get_planner(db: Session = Depends(get_db)):

    return db.query(models.Planner).all()


@router.get("/{id}", response_model=schemas.PlannerResponse)
def get_one(id: int, db: Session = Depends(get_db)):

    data = db.query(models.Planner).filter(
        models.Planner.id == id
    ).first()

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Planner tidak ditemukan"
        )

    return data


@router.put("/{id}", response_model=schemas.PlannerResponse)
def update(
    id: int,
    planner: schemas.PlannerCreate,
    db: Session = Depends(get_db)
):

    data = db.query(models.Planner).filter(
        models.Planner.id == id
    ).first()

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Planner tidak ditemukan"
        )

    data.subject = planner.subject
    data.schedule = planner.schedule

    db.commit()
    db.refresh(data)

    return data


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):

    data = db.query(models.Planner).filter(
        models.Planner.id == id
    ).first()

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Planner tidak ditemukan"
        )

    db.delete(data)
    db.commit()

    return {
        "message": "Planner berhasil dihapus"
    }