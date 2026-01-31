from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class CustomerBase(BaseModel):
    name:str
    email:Optional[EmailStr] = None
    phone:Optional[str] = None
    address:Optional[str] = None
    
class CustomerCreate(CustomerBase):
    pass

class CustomerResponse(CustomerBase):
    id:int
    created_at:datetime 
    updated_at:datetime

class CustomerUpdate(BaseModel):
    name:Optional[str] = None
    email:Optional[EmailStr] = None
    phone:Optional[str] = None
    address:Optional[str] = None
    