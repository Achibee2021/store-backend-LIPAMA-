from fastapi import APIRouter, Depends, HTTPException
from app.shemas.sales_shemas import (SalesCreate,SalesResponse,SalesUpdate)
from app.services.sales_service import (create_sales_service,get_all_sales_service
,get_sales_by_id_service,update_sales_service,delete_sales_service, void_sale_service)
from app.auth.roles import require_role
from app.shemas.auth_schema import SupervisorPrintRequest
from app.services.auth_service import verify_supervisor_pin
router = APIRouter()

@router.get('/', response_model=list[SalesResponse])
def get_sales():
    all_sales_items = get_all_sales_service()
    return all_sales_items

@router.get('/{id}/receipt', response_model=SalesResponse)
def get_sales_by_id(id: int):
    response = get_sales_by_id_service(id)
    return response

@router.get('/{id}', response_model=SalesResponse)
def reprint_receipt(id: int, 
                    data: SupervisorPrintRequest | None = None,
                    user=Depends(require_role("ADMIN"))):
    
    if user['role'] in ("ADMIN", "MANAGER"):
        return get_sales_by_id_service(id)
    
    supervisor = verify_supervisor_pin(data.pin)
    if not data or not supervisor:
        raise HTTPException(status_code=403, detail="Invalid supervisor PIN")
    return get_sales_by_id_service(id)

@router.post('/', response_model=SalesResponse)
def create_sales(sales: SalesCreate, 
                 user=Depends(require_role("EMPLOYEE", "ADMIN"))):
    created = create_sales_service(sales, cashier_id =user['sub'])
    return created

@router.put('/{id}', response_model=SalesResponse)
def update_sales(id: int, sales:SalesUpdate):
    response = update_sales_service(id, sales)
    return response

@router.delete('/{id}')
def delete_sales(id:int):
    response = delete_sales_service(id)
    return response

@router.post("/{id}/void", response_model=SalesResponse)
def void_sale(id:int,
              data:SupervisorPrintRequest | None = None,
              user=Depends(require_role("EMPLOYEE","ADMIN", "MANAGER"))
              ):
    if user["role"] not in ("ADMIN","MANAGER"):
        if not data:
            raise HTTPException(status_code=403, detail="Supervispr PIN required")
        
        supervisor = verify_supervisor_pin(data.pin)
        if not supervisor:
            raise HTTPException(status_code=403, detail="Invalid supervisor PIN")
        
    
    return void_sale_service(id, user["sub"])
    

