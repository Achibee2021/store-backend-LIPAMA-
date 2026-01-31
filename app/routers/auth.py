from fastapi import APIRouter, Response, HTTPException, Cookie
from app.shemas.user_shemas import UserLogin
from app.shemas.auth_schema import LoginResponse
from app.services.auth_service import login_user_service
from app.auth.jwt import decode_token, create_access_token, create_refresh_token

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=LoginResponse)
def login(user: UserLogin, response: Response):
    result = login_user_service(user)

    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")
  
    response.set_cookie(
        key="refresh_token",
        value=result["refresh_token"],
        httponly=True,
        secure=False,
        samesite="lax",
        path="/"
    )

    return {
        "access_token": result["access_token"],
        "user": result["user"]
    }

@router.post("/refresh")
def refresh_token(refresh_token: str = Cookie(None)):
    if not refresh_token:
        raise HTTPException(status_code=401, detail="Cookie not found")
    
    try:

        payload = decode_token(refresh_token)

        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid token type")
        
        new_access = create_access_token({
            "sub": payload["sub"],
            "role": payload.get("role")
        })

        return {"access_token": new_access}
    
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Token invalid:{str(e)}")

@router.post("/logout")
def logout(response: Response):
    response.delete_cookie("refresh_token", path="/")
    return {"message": "Logged out"}