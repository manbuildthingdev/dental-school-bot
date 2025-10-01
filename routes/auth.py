from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services import auth_db, jwt_handler

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

# Ensure DB exists and a default mentor account is created on startup
@router.on_event("startup")
def startup():
    auth_db.init_db()
    # Add a default mentor user if not already present
    if not auth_db.get_user("mentor1"):
        auth_db.add_user("mentor1", "password123", "mentor")
    # Add a default customer user if not already present
    if not auth_db.get_user("customer1"):
        auth_db.add_user("customer1", "password123", "customer")

@router.post("/login")
def login(req: LoginRequest):
    user = auth_db.get_user(req.username)
    if not user or user[1] != req.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    username, password, role = user
    token = jwt_handler.create_token(username, role)

    return {
        "token": token,
        "role": role
    }

@router.get("/roles")
def get_roles():
    return {"roles": ["customer", "mentor"]}
