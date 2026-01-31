from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    username:str 
    role:Optional[str] = 'EMPLOYEE'

class UserCreate(UserBase):
    password_hash:str

class UserResponse(BaseModel):
    id:int
    username:str
    password_hash:str
    role:str
    created_at:Optional[datetime] = None
    updated_at:Optional[datetime] = None
    supervisor_pin_hash:str

class UserUpdate(BaseModel):
    username:Optional[str] = None
    role:Optional[str] = None
    password_hash:Optional[str] = None
    supervisor_pin_hash:Optional[str] = None
   
class UserLogin(BaseModel):
    username:str
    password:str

class UserOut(BaseModel):
    id:int
    username: str
    role:str
    class Config:
        from_attributes = True