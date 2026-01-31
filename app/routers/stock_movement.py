from fastapi import APIRouter
from app.shemas.stock_movement_shemas import (StockMovementsCreate,StockMovementsResponse,StockMovementsUpdate)
from app.services.stock_movement_services import (create_stock_movements_service,get_all_stock_movements_service
,get_stock_movements_by_id_service,update_stock_movements_service,delete_stock_movements_service)
router = APIRouter()

@router.get('/', response_model=list[StockMovementsResponse])
def get_stock_movements():
    all_stock_movements_items = get_all_stock_movements_service()
    return all_stock_movements_items

@router.get('/{id}', response_model=StockMovementsResponse)
def get_stock_movements_by_id(id: int):
    response = get_stock_movements_by_id_service(id)
    return response

@router.post('/', response_model=StockMovementsResponse)
def create_stock_movements(stock_movements: StockMovementsCreate):
    created = create_stock_movements_service(stock_movements)
    return created

@router.put('/{id}', response_model=StockMovementsResponse)
def update_stock_movements(id: int, stock_movements:StockMovementsUpdate):
    response = update_stock_movements_service(id, stock_movements)
    return response

@router.delete('/{id}')
def delete_stock_movements(id:int):
    response = delete_stock_movements_service(id)
    return response