from app.database.connection import connect_to_DB
from fastapi import HTTPException
import bcrypt

def hash_password(password:str):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def get_all_users_service():
    result = [] # list to store database response
    db = connect_to_DB() # etablish connection to the database

    # SQL query to retrieve all the values in the database

    query = """ SELECT * FROM users"""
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
                raise HTTPException(status_code=404, detail='users not Found')
    finally:
        db.close()
    

def get_users_by_id_service(id):
    db = connect_to_DB()
    result = {}
    query = """ SELECT * FROM users WHERE id = %s """

    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            rw = cursor.fetchone()
            if rw:
                col_names = [i[0] for i in cursor.description]
                result = dict(zip(col_names, rw))
                return result
            else:
                raise HTTPException(status_code=404, detail=f'users {id} not found')
    finally:
        db.close() 
    

def create_users_service(users_data):
    db = connect_to_DB()
    add_fields = users_data.model_dump(exclude_none=True)
    if not add_fields:
        raise HTTPException(status_code=404, detail='No field found to add')
    
    hashed_pass = hash_password(users_data.password_hash)
    
    values = (users_data.username, hashed_pass, users_data.role)
    # query to insert values into database
    query = """
    INSERT INTO users
    (username,password_hash,role)
    VALUES (%s, %s, %s)"""
    
    try:
        with db.cursor() as cursor:
            cursor.execute(query, values)
            db.commit()
            result = cursor.lastrowid
            temp = get_users_by_id_service(result)
            return temp
    finally:
        db.close()
    


def update_users_service(id, users_data):
    db = connect_to_DB()
    update_fields = users_data.model_dump(exclude_none=True)
    if not update_fields:
        raise HTTPException(status_code=404, detail='No field found to update')
   

    if 'password_hash' in update_fields:
        hashed = update_fields.get('password_hash')
        update_fields['password_hash'] = hash_password(hashed)

    if 'supervisor_pin_hash' in update_fields:
        hashed = update_fields.get('supervisor_pin_hash')
        update_fields['supervisor_pin_hash'] = hash_password(hashed)
    # join the clauses to facilitate the querry
    join_parameters = ', '.join([f'{k} = %s' for k in update_fields.keys()])
    values = list(update_fields.values())
    values.append(id)

    query = f"""
    UPDATE users 
    SET 
    {join_parameters}
    WHERE id = %s
    """
    try:
        with db.cursor() as cursor:
                cursor.execute(query, values)
                db.commit()
                return get_users_by_id_service(id)
    finally:
        db.close()
    


def delete_users_service(id):
    result = {}
    db = connect_to_DB()
    query = """DELETE FROM users WHERE id = %s """
    try:
        with db.cursor() as cursor:
            cursor.execute(query, (id,))
            db.commit()
            rows_deleted = cursor.rowcount
            if rows_deleted != 0:
                result['Message'] = 'Deleting completed with success'
                return result
            else:
                raise HTTPException(status_code=404, detail=f'users{id} not found')
    finally:
        db.close()

def authenticate_users_service(user):
    db = connect_to_DB()
    query = """ SELECT id, username, role, password_hash FROM users WHERE username = %s """

    try:
        with db.cursor() as cursor:
            cursor.execute(query, (user.username,))
            row = cursor.fetchone()

            if not row:
                return None
            
            col_names = [i[0] for i in cursor.description]
            db_user = dict(zip(col_names, row))


            if bcrypt.checkpw(user.password.encode("utf-8")
                              , db_user['password_hash'].encode("utf-8")):
                db_user.pop('password_hash')
                return db_user
            return None
    finally:
        db.close() 
    
    