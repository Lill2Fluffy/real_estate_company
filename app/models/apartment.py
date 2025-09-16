from sqlmodel import SQLModel, Field
from typing import Optional
from decimal import Decimal

class Apartment(SQLModel, table=True):
    """Модель для квартиры"""
    
    id: Optional[int] = Field(default=None, primary_key=True)          
    address: str = Field(max_length=500)
    rooms: int
    price: Decimal
    metro: Optional[str] = Field(default=None, max_length=100)
    phone: Optional[str] = Field(default=None, max_length=20)
    total_area: Optional[float] = Field(default=None)
    useful_area: Optional[float] = Field(default=None)
    floor: Optional[int] = Field(default=None)
    building_type: Optional[str] = Field(default=None, max_length=50)
    district: Optional[str] = Field(default=None, max_length=100)    