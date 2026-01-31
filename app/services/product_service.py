from app.database.connection import connect_to_DB 
from fastapi import HTTPException
from app.services.category_service import get_category_by_id_service
from app.services.suppliers_service import get_supplier_by_id_service

# Function to get all products in the database
def get_all_products_service():
    result = [] # list to store database response
    db = connect_to_DB() # etablish connection to the database

    # SQL query to retrieve all the values in the database

    query = """ SELECT * FROM products"""
    # statement of excution and store response as a dictionnary
    try:
        with db.cursor() as cursor:
            cursor.execute(query)
            col_names = [i[0] for i in cursor.description]
            row_tuples = cursor.fetchall()
            if row_tuples:
                for row in row_tuples:
                    rw = dict(zip(col_names, row))
                    result.append(rw)
                return result
            else:
                raise HTTPException(status_code=404, detail='Empty Table')
    finally:
        db.close()
    

# Function to get product by id
def get_product_by_id_service(id):
    db = connect_to_DB()
    result = {}
    query = """ SELECT * FROM products WHERE id = %s """

    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            col_names = [i[0] for i in cursor.description]
            rw = cursor.fetchone()
            if rw:
                result = dict(zip(col_names, rw))
                return result
            else:
                raise HTTPException(status_code=404, detail=f'product {id} not found')
    finally:
        db.close() 
    
    

# Function to insert_value to a database
def create_product_service(product_data):
    db = connect_to_DB()
    result = 0

    # first check about the foreign key
    get_category_by_id_service(product_data.category_id)
    get_supplier_by_id_service(product_data.supplier_id)

    values = (product_data.name,product_data.barcode,product_data.price,
              product_data.cost_price,product_data.stock_quantity,
              product_data.category_id, product_data.supplier_id)
    
    query = """
    INSERT INTO products 
    (name,barcode,price,cost_price,stock_quantity,category_id,supplier_id)
    VALUES (%s, %s, %s, %s, %s, %s, %s)"""
    
    try:
        with db.cursor() as cursor:
            cursor.execute(query, values)
            db.commit()
            result = cursor.lastrowid
            temp = get_product_by_id_service(result)
            return temp
    finally:
        db.close()
    

# Updating value in the database
def update_product_service(id, product_data):
    db = connect_to_DB()
    result = {}
    update_fields = product_data.model_dump(exclude_none=True)
    if not update_fields:
        raise HTTPException(status_code=404, detail='No field found to update')
    parameters = []
    values = []

    for key, value in update_fields.items():
        parameters.append(f'{key} = %s')
        values.append(value)
    
    # join the clauses to facilitate the querry
    join_parameters = ', '.join(parameters)
    
    query = f"""
    UPDATE products 
    SET 
    {join_parameters}
    WHERE id = %s
    """
    get_product_by_id_service(id)
    values.append(id)
    try:
        with db.cursor() as cursor:
                cursor.execute(query, tuple(values))
                db.commit()
                result = get_product_by_id_service(id)
                return result
    finally:
        db.close()
    

#deleting products
def delete_product_service(id):
    result = {}
    db = connect_to_DB()
    query = """
    DELETE FROM products 
    WHERE id = %s """
    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            db.commit()
            rows_deleted = cursor.rowcount
            if rows_deleted != 0:
                result['Message'] = 'Deleting completed with success'
                return result
            else:
                raise HTTPException(status_code=404, detail=f'Product{id} not found')
    finally:
        db.close()
    