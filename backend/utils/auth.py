from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status
from utils.config import settings

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash a password"""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token"""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def verify_token(token: str) -> Optional[dict]:
    """Verify and decode a JWT token"""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None


def get_current_user_id(token: str) -> Optional[int]:
    """Extract user ID from JWT token"""
    payload = verify_token(token)
    if payload is None:
        return None
    return payload.get("sub")


def authenticate_user(email: str, password: str, db) -> Optional[dict]:
    """Authenticate a user with email and password"""
    # For mock database, we need to handle dict objects
    user = get_user_by_email(email, db)
    if not user:
        return None
    
    # Handle both dict and SQLAlchemy objects
    if isinstance(user, dict):
        hashed_password = user.get("hashed_password")
    else:
        hashed_password = user.hashed_password
    
    if not verify_password(password, hashed_password):
        return None
    
    return user


def get_user_by_email(email: str, db) -> Optional[dict]:
    """Get user by email"""
    # For mock database, search in the users dict
    if hasattr(db, 'db') and hasattr(db.db, 'users'):
        for user in db.db.users.values():
            if user.get("email") == email:
                return user
    return None


def get_user_by_username(username: str, db) -> Optional[dict]:
    """Get user by username"""
    # For mock database, search in the users dict
    if hasattr(db, 'db') and hasattr(db.db, 'users'):
        for user in db.db.users.values():
            if user.get("username") == username:
                return user
    return None


def create_user(user_data: dict, db) -> dict:
    """Create a new user"""
    # For mock database, add to users dict
    if hasattr(db, 'db') and hasattr(db.db, 'users'):
        user_id = db.db.user_id_counter
        user = {
            "id": user_id,
            "email": user_data["email"],
            "username": user_data["username"],
            "full_name": user_data["full_name"],
            "hashed_password": get_password_hash(user_data["password"]),
            "is_active": True,
            "is_verified": True,
            "bio": "",
            "timezone": "UTC",
            "notification_preferences": "{}",
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }
        db.db.users[user_id] = user
        db.db.user_id_counter += 1
        return user
    return None 