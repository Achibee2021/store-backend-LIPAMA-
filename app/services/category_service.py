from app.database.connection import connect_to_DB
from fastapi import HTTPException


def get_all_categories_service():
    result = [] # list to store database response
    db = connect_to_DB() # etablish connection to the database

    # SQL query to retrieve all the values in the database

    query = """ SELECT * FROM categories"""
    # statement of excution and store response as a dictionnary
    try:
        with db.cursor() as cursor:
            cursor.execute(query)
            row_tuples = cursor.fetchall()
            if row_tuples:
                col_names = [i[0] for i in cursor.description]
                for row in row_tuples:
                    rw = dict(zip(col_names, row))
                    result.append(rw)
                return result
            else:
                raise HTTPException(status_code=404, detail='No Categories Found')
    finally:
        db.close()
    

def get_category_by_id_service(id):
    db = connect_to_DB()
    result = {}
    query = """ SELECT * FROM categories WHERE id = %s """

    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            col_names = [i[0] for i in cursor.description]
            rw = cursor.fetchone()
            if rw:
                result = dict(zip(col_names, rw))
                return result
            else:
                raise HTTPException(status_code=404, detail=f'customer {id} not found')
    finally:
        db.close() 
    

def create_category_service(category_data):
    db = connect_to_DB()
    add_fields = category_data.model_dump(exclude_none=True)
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

    query = f"""INSERT INTO categories({join_parameters})
          VALUES ({join_encode})"""
    
    try:
        with db.cursor() as cursor:
            cursor.execute(query, tuple(values))
            db.commit()
            result = cursor.lastrowid
            temp = get_category_by_id_service(result)
            return temp
    finally:
        db.close()
    
    


def update_category_service(id, category_data):
    db = connect_to_DB()
    result = {}
    update_fields = category_data.model_dump(exclude_none=True)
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
    UPDATE categories 
    SET 
    {join_parameters} 
    WHERE id = %s
    """
    get_category_by_id_service(id)
    values.append(id)
    try:
        with db.cursor() as cursor:
                cursor.execute(query, tuple(values))
                db.commit()
                result = get_category_by_id_service(id)
                return result
    finally:
        db.close()
    

def delete_category_service(id):
    result = {}
    db = connect_to_DB()
    query = """DELETE FROM categories WHERE id = %s """

    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            db.commit()
            rows_deleted = cursor.rowcount
            if rows_deleted != 0:
                result['Message'] = 'Deleting completed with success'
                return result
            else:
                raise HTTPException(status_code=404, detail=f'customer{id} not found')
    finally:
        db.close()
    