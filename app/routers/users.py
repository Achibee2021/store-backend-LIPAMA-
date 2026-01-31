from fastapi import APIRouter
from app.shemas.user_shemas import (UserCreate,UserResponse,UserUpdate,UserLogin)
from app.services.user_service import (create_users_service,get_all_users_service
,get_users_by_id_service,update_users_service,delete_users_service,authenticate_users_service)
router = APIRouter()

@router.get('/', response_model=list[UserResponse])
def get_users():
    all_users_items = get_all_users_service()
    return all_users_items

@router.get('/{id}', response_model=UserResponse)
def get_users_by_id(id: int):
    response = get_users_by_id_service(id)
    return response

@router.post('/', response_model=UserResponse)
def create_users(users: UserCreate):
    created = create_users_service(users)
    return created

@router.put('/{id}', response_model=UserResponse)
def update_users(id: int, users:UserUpdate):
    response = update_users_service(id, users)
    return response

@router.delete('/{id}')
def delete_users(id:int):
    response = delete_users_service(id)
    return response
