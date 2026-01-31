from fastapi import APIRouter, HTTPException
from app.shemas.receipt_shemas import Receipt
from app.services.receipt_service import build_receipt

router = APIRouter(prefix="/receipts", tags=["Receipts"])

@router.get("/{sale_id}", response_class=Receipt)
def get_receipt(sale_id: int):
    receipt = build_receipt(sale_id)

    if not receipt:
        raise HTTPException(status_code=404, detail="Receipt not found")
    
    return receipt