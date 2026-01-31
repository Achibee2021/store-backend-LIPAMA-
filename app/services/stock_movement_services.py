from app.database.connection import connect_to_DB
from fastapi import HTTPException
from app.services.product_service import (get_product_by_id_service)


def get_all_stock_movements_service():
    result = [] # list to store database response
    db = connect_to_DB() # etablish connection to the database

    # SQL query to retrieve all the values in the database

    query = """ SELECT * FROM stock_movements"""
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
                raise HTTPException(status_code=404, detail='No Movement Found')
    finally:
        db.close()
    

def get_stock_movements_by_id_service(id):
    db = connect_to_DB()
    result = {}
    query = """ SELECT * FROM stock_movements WHERE id = %s """

    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            rw = cursor.fetchone()
            if rw:
                col_names = [i[0] for i in cursor.description]
                result = dict(zip(col_names, rw))
                return result
            else:
                raise HTTPException(status_code=404, detail=f'Element {id} not found')
    finally:
        db.close() 
    

def create_stock_movements_service(stock_movement_data):
    db = connect_to_DB()
    add_fields = stock_movement_data.model_dump(exclude_none=True)
    if not add_fields:
        raise HTTPException(status_code=404, detail='No field found to add')
    
    check_product = get_product_by_id_service(stock_movement_data.product_id)
    # join the clauses to facilitate the querry
    join_parameters = ', '.join(add_fields.keys())
    join_encode = ', '.join(['%s']*len(add_fields))
    values = list(add_fields.values())
    quantity = check_product.get('stock_quantity')
    # query to insert values into database
    query = f"""INSERT INTO stock_movements({join_parameters})
          VALUES ({join_encode})"""
    
    if stock_movement_data.movement_type.upper() not in ('IN','OUT'):
        raise HTTPException(status_code=404, detail="movement_type must be 'IN' or 'OUT' ")
    
    elif stock_movement_data.movement_type == 'IN':
        query_update = """
    UPDATE products 
    SET stock_quantity = stock_quantity + %s 
    WHERE id = %s
                """
    else: 
        if quantity < stock_movement_data.quantity:
            raise HTTPException(status_code=404, detail='Operation not possible values greather than stock_quantity')
        else:
            query_update = """
        UPDATE products 
        SET stock_quantity = stock_quantity - %s 
        WHERE id = %s
                    """
    try:
        with db.cursor() as cursor:
            cursor.execute(query, values)
            cursor.execute(query_update,(stock_movement_data.quantity,stock_movement_data.product_id))
            db.commit()
            result = cursor.lastrowid
            temp = get_stock_movements_by_id_service(result)
            
            return temp
    finally:
        db.close()
    


def update_stock_movements_service(id, customers_data):
    db = connect_to_DB()
    update_fields = customers_data.model_dump(exclude_none=True)
    if not update_fields:
        raise HTTPException(status_code=404, detail='No field found to update')
   

    # join the clauses to facilitate the querry
    join_parameters = ', '.join([f'{k} = %s' for k in update_fields.keys()])
    values = list(update_fields.values())
    get_stock_movements_by_id_service(id)
    values.append(id)

    query = f"""UPDATE stock_movements 
    SET 
    {join_parameters} WHERE id = %s
    """

    try:
        with db.cursor() as cursor:
                cursor.execute(query, values)
                db.commit()
                return get_stock_movements_by_id_service(id)
    finally:
        db.close()
    


def delete_stock_movements_service(id):
    result = {}
    db = None
    query = """DELETE FROM stock_movements WHERE id = %s """
    movement=get_stock_movements_by_id_service(id)
    product_id = movement.get('product_id')
    quantity = movement.get('quantity')
    movement_type = movement.get('movement_type')
    product = get_product_by_id_service(product_id)
    current_quantity = product.get('stock_quantity')
    if movement_type == 'IN':
        stock_quantity = current_quantity - quantity
        if stock_quantity <0:
            raise HTTPException(status_code=404, detail='cannot revert movement: resulting stock negative')
    else:
        stock_quantity = current_quantity + quantity

    try:
        
        db = connect_to_DB()
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            rows_deleted = cursor.rowcount
            if rows_deleted == 0:
                raise HTTPException(status_code=404, detail='Element not found')

            update_query = """UPDATE products SET stock_quantity = %s
            WHERE id = %s
            """
            cursor.execute(update_query, (stock_quantity, product_id))
            db.commit()
            result['Message'] = 'Deleting completed with success'
            return result
    except HTTPException:
        raise
    except Exception as e:
        if db:
            db.rollback()
        raise HTTPException(status_code=500, detail=f'Database error during deletion {e}')
        
    finally:
        if db:
            db.close()
    