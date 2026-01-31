from fastapi import APIRouter
from app.shemas.sales_items_shemas import (SalesItemsCreate,SalesItemsResponse,SalesItemsUpdate)
from app.services.sales_items_service import (create_sales_items_service,get_all_sales_items_service
,get_sales_items_by_id_service,update_sales_items_service,delete_sales_items_service)
router = APIRouter()

@router.get('/', response_model=list[SalesItemsResponse])
def get_sales_items():
    all_sales_items = get_all_sales_items_service()
    return all_sales_items

@router.get('/{id}', response_model=SalesItemsResponse)
def get_sales_items_by_id(id: int):
    response = get_sales_items_by_id_service(id)
    return response

@router.post('/', response_model=SalesItemsResponse)
def create_sales_items(sales_items: SalesItemsCreate):
    created = create_sales_items_service(sales_items)
    return created

@router.put('/{id}', response_model=SalesItemsResponse)
def update_sales_items(id: int, sales_items:SalesItemsUpdate):
    response = update_sales_items_service(id, sales_items)
    return response

@router.delete('/{id}')
def delete_sales_items(id:int):
    response = delete_sales_items_service(id)
    return response