from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import date
from decimal import Decimal

class Sale(SQLModel, table=True):
    """Модель для продажи квартиры"""
    
    id: Optional[int] = Field(default=None, primary_key=True)
    sale_date: date = Field(description="Дата продажи")
    owner_id: int = Field(foreign_key="owner.id", description="ID владельца")
    buyer_id: int = Field(foreign_key="buyer.id", description="ID покупателя")
    apartment_id: int = Field(foreign_key="apartment.id", description="ID квартиры")
    buyer_realtor_id: Optional[int] = Field(default=None, foreign_key="realtor.id", description="ID риэлтора покупателя")
    seller_realtor_id: Optional[int] = Field(default=None, foreign_key="realtor.id", description="ID риэлтора продавца")
    sale_price: Optional[Decimal] = Field(default=None, description="Цена продажи")  