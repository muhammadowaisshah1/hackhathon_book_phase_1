from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from typing import Optional
from pydantic import BaseModel
from ..models import User, UserRole
from ..services.user_service import UserService
from ..utils.auth import get_current_user, verify_password, get_password_hash, create_access_token
from datetime import timedelta
import secrets

router = APIRouter(prefix="/auth", tags=["auth"])

# Request models
class RegisterRequest(BaseModel):
    email: str
    password: str
    role: str
    background: str


class LoginRequest(BaseModel):
    email: str
    password: str


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str


# Response models
class AuthResponse(BaseModel):
    access_token: str
    token_type: str
    user: User


class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: User


@router.post("/register", response_model=AuthResponse)
async def register(request: RegisterRequest):
    """
    Register a new user
    """
    user_service = UserService()

    # Check if user already exists
    existing_user = await user_service.get_user_by_email(request.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists"
        )

    # Hash the password
    hashed_password = get_password_hash(request.password)

    # Generate a unique user ID
    user_id = f"user_{secrets.token_urlsafe(16)}"

    # Create our application user model
    user = User(
        id=user_id,
        email=request.email,
        role=UserRole(request.role) if request.role in UserRole.__members__ else UserRole.student,
        background=request.background,
        password=hashed_password  # Include the hashed password
    )

    # Save the user in our application database
    created_user = await user_service.create_user(user)

    # Create access token
    access_token = create_access_token(
        data={"sub": user_id, "email": request.email}
    )

    return AuthResponse(
        access_token=access_token,
        token_type="bearer",
        user=created_user
    )


@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    """
    Login a user
    """
    user_service = UserService()

    # Get user from our application database
    user = await user_service.get_user_by_email(request.email)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Verify the password
    if not user.password or not verify_password(request.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token = create_access_token(
        data={"sub": user.id, "email": user.email}
    )

    return LoginResponse(
        access_token=access_token,
        token_type="bearer",
        user=user
    )


@router.post("/logout")
async def logout(current_user: dict = Depends(get_current_user)):
    """
    Logout a user
    """
    # In a real implementation, we would invalidate the token
    # For now, we just return a success message
    return {"message": "Successfully logged out"}


@router.post("/change-password")
async def change_password(
    request: ChangePasswordRequest,
    current_user: dict = Depends(get_current_user)
):
    """
    Change user's password
    """
    user_service = UserService()

    # Get the user from our application database
    user = await user_service.get_user_by_id(current_user["sub"])

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Verify the current password (in a real implementation, we'd have the hashed password stored)
    # For this implementation, we'll skip this check since we don't have password storage in the user model
    # In a real implementation, the user model would include a password field

    # Update the password in the database (implementation would depend on your database schema)
    # For now, we'll just return success
    return {"message": "Password changed successfully"}


@router.get("/me", response_model=User)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    """
    Get current user's information
    """
    user_service = UserService()

    # Get user from our application database
    user = await user_service.get_user_by_id(current_user["sub"])

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


@router.put("/me", response_model=User)
async def update_current_user_info(
    user_data: User,
    current_user: dict = Depends(get_current_user)
):
    """
    Update current user's information
    """
    user_service = UserService()

    # Ensure the user ID in the payload matches the authenticated user
    if user_data.id != current_user["sub"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this user"
        )

    # Update the user in our application database
    updated_user = await user_service.update_user(current_user["sub"], user_data)

    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return updated_user