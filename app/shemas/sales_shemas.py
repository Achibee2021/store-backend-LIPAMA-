from pydantic import BaseModel
from datetime import datetime
from decimal import Decimal
from typing import Optional, List
from app.shemas.sales_items_shemas import SalesItemsCreate, SalesItemsResponse

class SalesBase(BaseModel):
    customer_id:int | None
    
    amount_received:Decimal
    change_amount:Decimal
    total_amount:Decimal
    payment_method:str
    
    
class SalesCreate(SalesBase):
    status:Optional[str] = None
    sales_items:List[SalesItemsCreate]

class SalesResponse(SalesBase):
    id:int
    
    status:str
    voided_at:datetime | None = None
    voided_by: int | None = None
    sale_date:datetime 
    sales_items:List[SalesItemsResponse]

class SalesUpdate(BaseModel):
    total_amount:Optional[Decimal]= None
    payment_method:Optional[str]= None
    