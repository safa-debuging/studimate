from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models


router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)


@router.get("/{user_id}")
def get_profile(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()


    if not user:
        raise HTTPException(
            status_code=404,
            detail="User tidak ditemukan"
        )


    return {
        "status": "success",
        "data": {
            "id": user.id,
            "fullname": user.fullname,
            "email": user.email,
            "created_at": user.created_at
        }
    }