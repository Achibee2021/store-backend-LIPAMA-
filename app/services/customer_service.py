from app.database.connection import connect_to_DB
from fastapi import HTTPException


def get_all_customers_service():
    result = [] # list to store database response
    db = connect_to_DB() # etablish connection to the database

    # SQL query to retrieve all the values in the database

    query = """ SELECT * FROM customers"""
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
                raise HTTPException(status_code=404, detail='No Customers Found')
    finally:
        db.close()
    

def get_customers_by_id_service(id):
    db = connect_to_DB()
    result = {}
    query = """ SELECT * FROM customers WHERE id = %s """

    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            rw = cursor.fetchone()
            if rw:
                col_names = [i[0] for i in cursor.description]
                result = dict(zip(col_names, rw))
                return result
            else:
                raise HTTPException(status_code=404, detail=f'customer {id} not found')
    finally:
        db.close() 
    

def create_customers_service(customers_data):
    db = connect_to_DB()
    add_fields = customers_data.model_dump(exclude_none=True)
    if not add_fields:
        raise HTTPException(status_code=404, detail='No field found to add')
    
    
    # join the clauses to facilitate the querry
    join_parameters = ', '.join(add_fields.keys())
    join_encode = ', '.join(['%s']*len(add_fields))
    values = list(add_fields.values())

    # query to insert values into database
    query = f"""
    INSERT INTO customers
    ({join_parameters})
    VALUES ({join_encode})"""
    
    try:
        with db.cursor() as cursor:
            cursor.execute(query, values)
            db.commit()
            result = cursor.lastrowid
        temp = get_customers_by_id_service(result)
        return temp
    finally:
        db.close()


def update_customers_service(id, customers_data):
    db = connect_to_DB()
    update_fields = customers_data.model_dump(exclude_none=True)
    if not update_fields:
        raise HTTPException(status_code=404, detail='No field found to update')
   

    # join the clauses to facilitate the querry
    join_parameters = ', '.join([f'{k} = %s' for k in update_fields.keys()])
    values = list(update_fields.values())

    get_customers_by_id_service(id)
    values.append(id)

    query = f"""
    UPDATE customers 
    SET 
    {join_parameters}
    WHERE id = %s
    """
    try:
        with db.cursor() as cursor:
            cursor.execute(query, values)
            db.commit()
    
            return get_customers_by_id_service(id)
    finally:
        db.close()


def delete_customers_service(id):
    result = {}
    db = connect_to_DB()
    query = """DELETE FROM customers WHERE id = %s """

    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            db.commit()
            rows_deleted = cursor.rowcount
            if rows_deleted != 0:
                result['Message'] = 'Deleting completed with success'
                return result
            else:
                raise HTTPException(status_code=404, detail=f'Customer{id} not found')
    finally:
        db.close()
    