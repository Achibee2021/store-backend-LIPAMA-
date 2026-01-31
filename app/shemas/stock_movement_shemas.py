from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class StockMovementsBase(BaseModel):
    quantity:int
    movement_type:str
    product_id:int
    note:Optional[str] = None
    
class StockMovementsCreate(StockMovementsBase):
    pass

class StockMovementsResponse(StockMovementsBase):
    id:int
    created_at:Optional[datetime] = None
    updated_at:Optional[datetime] = None

class StockMovementsUpdate(BaseModel):
    quantity:Optional[int] = None
    note:Optional[str] = None
    movement_type:Optional[str] = None
    
    