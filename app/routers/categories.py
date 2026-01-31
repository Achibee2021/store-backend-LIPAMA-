from fastapi import APIRouter
from app.shemas.category_shemas import (CategoryCreate, CategoryResponse,CategoryUpdate)
from app.services.category_service import (create_category_service, get_category_by_id_service
,delete_category_service,update_category_service,get_all_categories_service)
router = APIRouter()

@router.get('/', response_model=list[CategoryResponse])
def get_categories():
    all_products = get_all_categories_service()
    return all_products

@router.get('/{id}', response_model=CategoryResponse)
def get_categories_by_id(id: int):
    response = get_category_by_id_service(id)
    return response

@router.post('/', response_model=CategoryResponse)
def create_category(category: CategoryCreate):
    created = create_category_service(category)
    return created

@router.put('/{id}', response_model=CategoryResponse)
def update_category(id: int, category:CategoryUpdate):
    response = update_category_service(id, category)
    return response

@router.delete('/{id}')
def delete_category(id:int):
    response = delete_category_service(id)
    return response