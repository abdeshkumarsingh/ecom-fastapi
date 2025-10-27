from .. import models, schemas, oauth2
from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..database import get_db
from typing import List, Optional

router = APIRouter(prefix="/items", tags=["Items"])

# @router.get("/", response_model=List[schemas.Items])
@router.get("/", response_model=List[schemas.ItemsOut])
def get_items(conn: Session = Depends(get_db), limit: int = 10, skip: int = 0, search: Optional[str] = "" ):
    # all_items = conn.query(models.Items).filter(models.Items.name.contains(search)).limit(limit).offset(skip).all()    

    t_posts = conn.query(models.Items, func.count(models.Votes.item_id).label("votes")).join(models.Votes, models.Votes.item_id == models.Items.id, isouter=True).group_by(models.Items.id).filter(models.Items.name.contains(search)).limit(limit).offset(skip).all()
    # print(t_posts)
    return t_posts



@router.post("/", status_code = status.HTTP_201_CREATED, response_model=schemas.Items)
def create_item(item: schemas.CreateItem, conn: Session = Depends(get_db), current_user: models.Users = Depends(oauth2.get_current_user) ):

    try:
        new_item = models.Items(**item.dict(), created_by=current_user.id)
        conn.add(new_item)
        conn.commit()
        conn.refresh(new_item)
        return new_item
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create item: {e}")



@router.get("/{item_id}" , response_model=schemas.ItemsOut)
def get_item(item_id: int, conn: Session = Depends(get_db)):

    # item = conn.query(models.Items).filter(models.Items.id == item_id).first()

    item = conn.query(models.Items, func.count(models.Votes.item_id).label("votes")).join(models.Votes, models.Votes.item_id == models.Items.id, isouter=True).group_by(models.Items.id).filter(models.Items.id == item_id).first()

    if item == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    
    return item
   


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, conn: Session = Depends(get_db), current_user: models.Users = Depends(oauth2.get_current_user) ):
    item = conn.query(models.Items).filter(models.Items.id == item_id).first()

    if item == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    
    if item.created_by != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")

    
    conn.delete(item)
    conn.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
    



@router.put("/{item_id}", response_model=schemas.Items)
def update_item(item_id: int, item: schemas.CreateItem, conn: Session = Depends(get_db), current_user: models.Users = Depends(oauth2.get_current_user) ):

    # try:
    existing_item = conn.query(models.Items).filter(models.Items.id == item_id).first()

    if existing_item == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
        
    if existing_item.created_by != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")
        
        
    for key, value in item.dict().items():
        setattr(existing_item, key, value)
    conn.commit()
    conn.refresh(existing_item)
    return existing_item
        
    # except Exception as e:
    #     conn.rollback()
    #     raise HTTPException(status_code=500, detail=f"Failed to update item: {e}")    
