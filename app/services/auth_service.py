from app.auth.jwt import create_access_token, create_refresh_token
from app.services.user_service import authenticate_users_service
import bcrypt
from app.database.connection import connect_to_DB

def login_user_service(user):
    db_user = authenticate_users_service(user)

    if not db_user:
        return None
    
    access_token = create_access_token({
        "sub": str(db_user["id"]),
        "role": db_user["role"].upper()
    })

    refresh_token = create_refresh_token({
        "sub": str(db_user["id"]),
        "role": db_user["role"].upper()
    })

    
    return {
        "access_token": access_token,
        "refresh_token" : refresh_token,
        "user": {
            "id": db_user["id"],
            "username": db_user["username"],
            "role": db_user["role"].upper()
        }
    }

def verify_supervisor_pin(pin: str):
    db = connect_to_DB()

    try:
        with db.cursor(dictionary=True) as cursor:
            cursor.execute("""
                SELECT id, role, supervisor_pin_hash 
                FROM users
                WHERE role IN ('ADMIN', 'SUPERVISOR')
                    """)
            supervisors = cursor.fetchall()

            for user in supervisors:
                if user["supervisor_pin_hash"]:
                    if bcrypt.checkpw(
                        pin.encode(), user["supervisor_pin_hash"].encode()
                    ):
                        return user
            return None
    finally :
        db.close()