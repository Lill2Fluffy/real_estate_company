from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import date

class Owner(SQLModel, table=True):
    """Модель для владельца квартиры"""
    
    id: Optional[int] = Field(default=None, primary_key=True)
    last_name: str = Field(max_length=100)
    first_name: str = Field(max_length=100)
    middle_name: str = Field(max_length=100)
    phone: Optional[str] = Field(default=None, max_length=20)
    passport_series: Optional[str] = Field(default=None, max_length=10)
    passport_number: Optional[str] = Field(default=None, max_length=20)
    passport_issued_by: Optional[str] = Field(default=None, max_length=200)
    passport_issued_date: Optional[date] = Field(default=None)  