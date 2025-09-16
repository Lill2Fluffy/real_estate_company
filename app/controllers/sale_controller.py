from typing import Optional
from sqlmodel import Session, select
from app.db.database import engine
from app.models.sale import Sale
from datetime import date
from decimal import Decimal

def create_sale(sale_date_data: date, owner_id_data: int, buyer_id_data: int, apartment_id_data: int,
               buyer_realtor_id_data: Optional[int] = None, seller_realtor_id_data: Optional[int] = None,
               sale_price_data: Optional[Decimal] = None) -> Optional[Sale]:
    """
    Добавление продажи
    :return: информация о добавленной продаже
    """
    with Session(engine) as session:
        sale = Sale(
            sale_date=sale_date_data,
            owner_id=owner_id_data,
            buyer_id=buyer_id_data,
            apartment_id=apartment_id_data,
            buyer_realtor_id=buyer_realtor_id_data,
            seller_realtor_id=seller_realtor_id_data,
            sale_price=sale_price_data
        )
        session.add(sale)
        session.commit()
        session.refresh(sale)
        return sale

def list_sales() -> list[Sale]:
    """
    Вывод списка продаж
    :return: список продаж
    """
    with Session(engine) as session:
        sales = session.exec(select(Sale)).all()
        return list(sales)



def edit_sale(id_sale: int, new_sale_date: Optional[date] = None, new_owner_id: Optional[int] = None,
             new_buyer_id: Optional[int] = None, new_apartment_id: Optional[int] = None,
             new_buyer_realtor_id: Optional[int] = None, new_seller_realtor_id: Optional[int] = None,
             new_sale_price: Optional[Decimal] = None) -> Optional[Sale]:
    """
    Редактирование продажи
    :param id_sale: идентификатор изменяемой продажи
    :return: продажа с изменениями
    """
    with Session(engine) as session:
        sale = session.get(Sale, id_sale)
        if sale:
            if new_sale_date is not None:
                sale.sale_date = new_sale_date
            if new_owner_id is not None:
                sale.owner_id = new_owner_id
            if new_buyer_id is not None:
                sale.buyer_id = new_buyer_id
            if new_apartment_id is not None:
                sale.apartment_id = new_apartment_id
            if new_buyer_realtor_id is not None:
                sale.buyer_realtor_id = new_buyer_realtor_id
            if new_seller_realtor_id is not None:
                sale.seller_realtor_id = new_seller_realtor_id
            if new_sale_price is not None:
                sale.sale_price = new_sale_price
            session.commit()
            session.refresh(sale)
            return sale
    return None

def del_sale(id_sale: int) -> bool:
    """
    Удаление продажи
    :param id_sale: идентификатор продажи
    :return: True/False
    """
    with Session(engine) as session:
        sale = session.get(Sale, id_sale)
        if sale:
            session.delete(sale)
            session.commit()
            return True
        return False