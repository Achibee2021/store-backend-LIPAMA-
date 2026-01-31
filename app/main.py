from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.products import router as products_router
from app.routers.categories import router as categories_router
from app.routers.sales import router as sale_router
from app.routers.users import router as user_router
from app.routers.customer import router as customer_router
from app.routers.sales_items import router as sales_items_router
from app.routers.stock_movement import router as stock_movement_router
from app.routers.suppliers import router as suppliers_router
from app.routers import auth



app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(categories_router, prefix='/categories')
app.include_router(suppliers_router, prefix='/suppliers')
app.include_router(products_router, prefix='/products')
app.include_router(user_router, prefix='/user')
app.include_router(customer_router, prefix='/customers')
app.include_router(sale_router, prefix='/sales')
app.include_router(sales_items_router, prefix='/sales_items')
app.include_router(stock_movement_router, prefix='/stock_movement')
app.include_router(auth.router)




@app.get('/')
def root():
    return {'message': 'is Running'}