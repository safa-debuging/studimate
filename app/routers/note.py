from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)


@router.post("/", response_model=schemas.NoteResponse)
def create_note(
    note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):

    new_note = models.Note(
        title=note.title,
        content=note.content,
        owner_id=1
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


@router.get("/", response_model=list[schemas.NoteResponse])
def get_notes(db: Session = Depends(get_db)):
    return db.query(models.Note).all()


@router.get("/{id}", response_model=schemas.NoteResponse)
def get_note(id: int, db: Session = Depends(get_db)):

    note = db.query(models.Note).filter(
        models.Note.id == id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note tidak ditemukan"
        )

    return note


@router.put("/{id}", response_model=schemas.NoteResponse)
def update_note(
    id: int,
    data: schemas.NoteCreate,
    db: Session = Depends(get_db)
):

    note = db.query(models.Note).filter(
        models.Note.id == id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note tidak ditemukan"
        )

    note.title = data.title
    note.content = data.content

    db.commit()
    db.refresh(note)

    return note


@router.delete("/{id}")
def delete_note(
    id: int,
    db: Session = Depends(get_db)
):

    note = db.query(models.Note).filter(
        models.Note.id == id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note tidak ditemukan"
        )

    db.delete(note)
    db.commit()

    return {
        "message": "Note berhasil dihapus"
    }