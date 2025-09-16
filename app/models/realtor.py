from sqlmodel import SQLModel, Field
from typing import Optional

class Realtor(SQLModel, table=True):
    """Модель для риэлтора"""
    
    id: Optional[int] = Field(default=None, primary_key=True)
    last_name: str = Field(max_length=100)
    first_name: str = Field(max_length=100)
    middle_name: str = Field(max_length=100)
    phone: Optional[str] = Field(default=None, max_length=20)  