from fastapi import APIRouter, HTTPException
from ..models import LoginRequest, LoginResponse
from ..auth import verify_user, create_token

router = APIRouter()


@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest):
    user = verify_user(request.username, request.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token(user["username"], user["role"])
    return LoginResponse(
        token=token,
        role=user["role"],
        name=user["name"],
    )
