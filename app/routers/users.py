from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.user_auth import create_user, authenticate_user

router = APIRouter()

class RegisterUser(BaseModel):
    username: str
    email: str
    password: str

class LoginUser(BaseModel):
    username: str
    password: str

@router.post("/register")
def register(user: RegisterUser):
    if create_user(user.username, user.email, user.password):
        return {"message": "User registered"}
    raise HTTPException(status_code=400, detail="User already exists")

@router.post("/login")
def login(user: LoginUser):
    if authenticate_user(user.username, user.password):
        return {"message": "Login successful"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

# from fastapi import APIRouter, HTTPException
# from pydantic import BaseModel
# from app.services.user_auth import create_user, authenticate_user, get_user_by_email

# router = APIRouter()

# class RegisterUser(BaseModel):
#     username: str
#     email: str
#     password: str

# class LoginUser(BaseModel):
#     username: str
#     password: str

# @router.post("/register")
# def register(user: RegisterUser):
#     if create_user(user.username, user.email, user.password):
#         return {"message": "User registered"}
#     raise HTTPException(status_code=400, detail="User already exists")

# @router.post("/login")
# def login(user: LoginUser):
#     if authenticate_user(user.username, user.password):
#         # Fetch full user details to return
#         db_user = get_user_by_email(user.username)
#         if not db_user:
#             raise HTTPException(status_code=404, detail="User not found")
#         return {
#             "username": db_user.username,
#             "email": db_user.email
#         }
#     raise HTTPException(status_code=401, detail="Invalid credentials")
