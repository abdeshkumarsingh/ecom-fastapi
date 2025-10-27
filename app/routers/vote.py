from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models, schemas, oauth2
from ..database import get_db


router = APIRouter(prefix="/vote", tags=["Votes"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(vote: schemas.Vote, conn: Session = Depends(get_db), current_user: models.Users = Depends(oauth2.get_current_user)):
    item = conn.query(models.Items).filter(models.Items.id == vote.item_id).first()

    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    
    vote_query = conn.query(models.Votes).filter(models.Votes.item_id == vote.item_id, models.Votes.user_id == current_user.id)
    found_vote = vote_query.first()

    if vote.dir == 1:
        if found_vote:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="You have already voted for this item")
        
        new_vote = models.Votes(item_id=vote.item_id, user_id=current_user.id)
        conn.add(new_vote)
        conn.commit()
        return {"message": "Successfully added vote"}
    else:
        if not found_vote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vote does not exist")
        
        vote_query.delete(synchronize_session=False)
        conn.commit()
        return {"message": "Successfully removed vote"}