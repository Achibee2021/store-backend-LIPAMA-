from fastapi import APIRouter
from app.shemas.suppliers_shemas import (SuppliersCreate,SuppliersResponse,SuppliersUpdate)
from app.services.suppliers_service import (create_suppliers_service,get_all_suppliers_service
,get_supplier_by_id_service,update_supplier_service,delete_supplier_service)
router = APIRouter()

@router.get('/', response_model=list[SuppliersResponse])
def get_suppliers():
    all_suppliers = get_all_suppliers_service()
    return all_suppliers

@router.get('/{id}', response_model=SuppliersResponse)
def get_suppliers_by_id(id: int):
    response = get_supplier_by_id_service(id)
    return response

@router.post('/', response_model=SuppliersResponse)
def create_suppliers(suppliers: SuppliersCreate):
    created = create_suppliers_service(suppliers)
    return created

@router.put('/{id}', response_model=SuppliersResponse)
def update_suppliers(id: int, suppliers:SuppliersUpdate):
    response = update_supplier_service(id, suppliers)
    return response

@router.delete('/{id}')
def delete_suppliers(id:int):
    response = delete_supplier_service(id)
    return response