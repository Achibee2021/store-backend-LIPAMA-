from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class SuppliersBase(BaseModel):
   name : str
   phone:str
   email:Optional[EmailStr] = None
   address:Optional[str] = None

class SuppliersCreate(SuppliersBase):
    pass

class SuppliersResponse(SuppliersBase):
    id:int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class SuppliersUpdate(BaseModel):
    name : Optional[str]= None
    phone :Optional[str]= None
    email: Optional[EmailStr]= None
    address: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    