from fastapi import APIRouter
from app.shemas.customer_shemas import (CustomerCreate,CustomerResponse,CustomerUpdate)
from app.services.customer_service import (create_customers_service,get_all_customers_service
,get_customers_by_id_service,update_customers_service,delete_customers_service)
router = APIRouter()

@router.get('/', response_model=list[CustomerResponse])
def get_customers():
    all_customers_items = get_all_customers_service()
    return all_customers_items

@router.get('/{id}', response_model=CustomerResponse)
def get_customers_by_id(id: int):
    response = get_customers_by_id_service(id)
    return response

@router.post('/', response_model=CustomerResponse)
def create_customers(customers: CustomerCreate):
    created = create_customers_service(customers)
    return created

@router.put('/{id}', response_model=CustomerResponse)
def update_customers(id: int, customers:CustomerUpdate):
    response = update_customers_service(id, customers)
    return response

@router.delete('/{id}')
def delete_customers(id:int):
    response = delete_customers_service(id)
    return response