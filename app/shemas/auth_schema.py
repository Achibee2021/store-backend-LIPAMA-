from pydantic import BaseModel
from app.shemas.user_shemas import UserOut

class LoginResponse(BaseModel):
    access_token:str
    user:UserOut

class SupervisorPrintRequest(BaseModel):
    pin: str