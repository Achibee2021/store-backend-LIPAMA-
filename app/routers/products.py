from fastapi import APIRouter
from app.shemas.product_shemas import (ProductCreate, ProductUpdate, ProductResponse)
from app.services.product_service import (create_product_service, get_all_products_service,
get_product_by_id_service,update_product_service,delete_product_service)
router = APIRouter()

@router.get('/', response_model=list[ProductResponse])
def get_product():
    all_products = get_all_products_service()
    return all_products

@router.get('/{id}', response_model=ProductResponse)
def get_product_by_id(id: int):
    response = get_product_by_id_service(id)
    return response

@router.post('/', response_model=ProductResponse)
def create_product(product: ProductCreate):
    created = create_product_service(product)
    return created

@router.put('/{id}', response_model=ProductResponse)
def update_product(id: int, product:ProductUpdate):
    response = update_product_service(id, product)
    return response

@router.delete('/{id}')
def delete_product(id:int):
    response = delete_product_service(id)
    return response