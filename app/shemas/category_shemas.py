from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CategoryBase(BaseModel):
    name:str
    description:Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class CategoryResponse(CategoryBase):
    id:int
    created_at:Optional[datetime]
    updated_at:Optional[datetime]

class CategoryUpdate(BaseModel):
    name:Optional[str] = None
    description:Optional[str] = None
    created_at:Optional[datetime]= None
    updated_at:Optional[datetime]= None