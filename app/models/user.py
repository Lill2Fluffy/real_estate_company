from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class User(SQLModel, table=True):
    """Модель для пользователей системы"""
    
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(max_length=50, unique=True, index=True)
    email: Optional[str] = Field(default=None, max_length=100, unique=True, index=True)
    password_hash: str = Field(max_length=255)
    age: Optional[int] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.now)
    is_active: bool = Field(default=True)