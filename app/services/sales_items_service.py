from app.database.connection import connect_to_DB
from fastapi import HTTPException


def get_all_sales_items_service():
    result = [] # list to store database response
    db = connect_to_DB() # etablish connection to the database

    # SQL query to retrieve all the values in the database

    query = """ SELECT * FROM sales_items"""
    # statement of excution and store response as a dictionnary
    with db.cursor() as cursor:
        cursor.execute(query)
        col_names = [i[0] for i in cursor.description]
        row_tuples = cursor.fetchall()
        if row_tuples:
            for row in row_tuples:
                rw = dict(zip(col_names, row))
                result.append(rw)
        else:
             raise HTTPException(status_code=404, detail='Empty Table')
    db.close()
    return result

def get_sales_items_by_id_service(id):
    db = connect_to_DB()
    result = {}
    query = """ SELECT * FROM sales_items WHERE id = %s """
    with db.cursor() as cursor:
        cursor.execute(query, (id,))
        col_names = [i[0] for i in cursor.description]
        rw = cursor.fetchone()
        if rw:
            result = dict(zip(col_names, rw))
        else:
            raise HTTPException(status_code=404, detail='passed ID not found')
    db.close() 
    return result

def create_sales_items_service(sales_items_data):
    db = connect_to_DB()
    add_fields = sales_items_data.model_dump(exclude_none=True)
    if not add_fields:
        raise HTTPException(status_code=404, detail='No field found to add')
    parameters = []
    values = []
    encode = []

    for key, value in add_fields.items():
        parameters.append(f'{key}')
        values.append(value)
        encode.append('%s')
    
    # join the clauses to facilitate the querry
    join_parameters = ', '.join(parameters)
    join_encode = ', '.join(encode)
    result = 0

    query = f"""INSERT INTO sales_items ({join_parameters})
          VALUES ({join_encode})"""
    
    with db.cursor() as cursor:
        cursor.execute(query, tuple(values))
        db.commit()
        result = cursor.lastrowid
    db.close()
    temp = get_sales_items_by_id_service(result)
    return temp


def update_sales_items_service(id, sales_items_data):
    db = connect_to_DB()
    result = {}
    update_fields = sales_items_data.model_dump(exclude_none=True)
    if not update_fields:
        raise HTTPException(status_code=404, detail='No field found to update')
    parameters = []
    values = []

    for key, value in update_fields.items():
        parameters.append(f'{key} = %s')
        values.append(value)
    
    # join the clauses to facilitate the querry
    join_parameters = ', '.join(parameters)
    
    query = """UPDATE sales_items 
    SET 
    {} WHERE id = %s
    """.format(join_parameters)
    values.append(id)

    with db.cursor() as cursor:
            cursor.execute(query, tuple(values))
            db.commit()
            result = get_sales_items_by_id_service(id)
    db.close()
    return result

def delete_sales_items_service(id):
    result = {}
    db = connect_to_DB()
    query = """DELETE FROM sales_items WHERE id = %s """
    with db.cursor() as cursor:
         cursor.execute(query, (id,))
         db.commit()
         rows_deleted = cursor.rowcount
         if rows_deleted != 0:
            result['Message'] = 'Deleting completed with success'
         else:
            raise HTTPException(status_code=404, detail='Element not found')
    db.close()
    return result