from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime


class UserRegister(BaseModel):
    """User registration request schema"""
    email: EmailStr
    username: str
    full_name: str
    password: str
    
    @validator('username')
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('Username must be alphanumeric')
        if len(v) < 3:
            raise ValueError('Username must be at least 3 characters')
        if len(v) > 20:
            raise ValueError('Username must be less than 20 characters')
        return v
    
    @validator('password')
    def password_strength(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters')
        return v


class UserLogin(BaseModel):
    """User login request schema"""
    email: EmailStr
    password: str


class Token(BaseModel):
    """JWT token response schema"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenData(BaseModel):
    """Token payload data"""
    user_id: Optional[int] = None


class UserResponse(BaseModel):
    """User response schema (without sensitive data)"""
    id: int
    email: str
    username: str
    full_name: str
    is_active: bool
    is_verified: bool
    bio: Optional[str] = None
    timezone: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class UserProfile(BaseModel):
    """User profile update schema"""
    full_name: Optional[str] = None
    bio: Optional[str] = None
    timezone: Optional[str] = None
    notification_preferences: Optional[dict] = None


class PasswordChange(BaseModel):
    """Password change request schema"""
    current_password: str
    new_password: str
    
    @validator('new_password')
    def password_strength(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters')
        return v


class ForgotPassword(BaseModel):
    """Forgot password request schema"""
    email: EmailStr


class ResetPassword(BaseModel):
    """Reset password request schema"""
    token: str
    new_password: str
    
    @validator('new_password')
    def password_strength(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters')
        return v 