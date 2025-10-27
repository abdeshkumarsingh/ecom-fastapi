from .. import models, schemas, utils
from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from ..database import get_db
from typing import List


router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", status_code = status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_item(user: schemas.CreateUser, conn: Session = Depends(get_db)):
    try:
        user.password = utils.get_password_hash(user.password)
        new_user = models.Users(**user.dict())
        conn.add(new_user)
        conn.commit()
        conn.refresh(new_user)
        return new_user
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create user: {e}")
    
@router.get("/{user_id}" , response_model=schemas.UserOut)
def get_user(user_id: int, conn: Session = Depends(get_db)):
    user = conn.query(models.Users).filter(models.Users.id == user_id).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id: {user_id} was not found")
    return user
   