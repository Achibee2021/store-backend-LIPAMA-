from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
from datetime import datetime

class SalesItemsBase(BaseModel):
    quantity : int
    unit_price:Decimal
    product_id:int
    line_total:Decimal

class SalesItemsCreate(SalesItemsBase):
    pass

class SalesItemsResponse(SalesItemsBase):
    product_name:str

class SalesItemsUpdate(BaseModel):
    quantity : Optional[int]= None
    unit_price :Optional[Decimal]= None
    line_total:Optional[Decimal] = None

class SalesItemsDB(SalesItemsBase):
    sale_id: int
    
    