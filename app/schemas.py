from pydantic import BaseModel, EmailStr, conint
from datetime import datetime
from typing import Optional, Annotated

class ItemsBase(BaseModel):
    name: str
    description: str | None = None
    price: float
    published: bool = True

class CreateItem(ItemsBase):
    pass  

class CreateUser(BaseModel):
    email: EmailStr
    password: str 

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Items(ItemsBase):
    id: int
    created_at: datetime
    created_by: int
    owner: UserOut

    class Config:
        orm_mode = True

class ItemsOut(BaseModel):
    Items: Items
    votes: int

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[str] = None

class Vote(BaseModel):
    item_id: int
    dir: Annotated[int, conint(le=1)]