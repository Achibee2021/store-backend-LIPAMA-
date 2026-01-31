from pydantic import BaseModel
from datetime import datetime
from decimal import Decimal
from typing import Optional

class ProductBase(BaseModel):
   name : str
   barcode :str

class ProductCreate(ProductBase):
    price: Decimal 
    cost_price:Decimal
    stock_quantity: int
    category_id: int
    supplier_id: int

class ProductResponse(ProductBase):
    id:int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    price: Decimal 
    cost_price:Decimal
    stock_quantity: int
    category_id: int
    supplier_id: int

class ProductUpdate(BaseModel):
    name : Optional[str]= None
    barcode :Optional[str]= None
    price: Optional[Decimal]= None
    cost_price: Optional[Decimal] = None
    stock_quantity: Optional[int]= None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime]= None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None