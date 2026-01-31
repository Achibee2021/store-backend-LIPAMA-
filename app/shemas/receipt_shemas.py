from pydantic import BaseModel
from datetime import datetime
from decimal import Decimal
from typing import List

class ReceiptItem(BaseModel):
    product_id: int
    product_name: str
    quantity:int
    unit_price: Decimal
    line_total: Decimal

class Receipt(BaseModel):
    id: int
    sale_date: datetime

    #cashier_id: int
    cashier_name: str | None 

    payment_method: str
    amount_received: Decimal
    change_amount: Decimal
    total_amount: Decimal
    status:str

    sales_items: List[ReceiptItem]

    class Config:
        from_attributes = True