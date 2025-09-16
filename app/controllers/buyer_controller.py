from typing import Optional
from sqlmodel import Session, select
from app.db.database import engine
from app.models.buyer import Buyer
from datetime import date

def create_buyer(last_name: str, first_name: str, middle_name: str,
                phone: Optional[str] = None, passport_series: Optional[str] = None,
                passport_number: Optional[str] = None, passport_issued_by: Optional[str] = None,
                passport_issued_date: Optional[date] = None) -> Optional[Buyer]:
    """
    Добавление покупателя
    :return: информация о добавленном покупателе
    """
    with Session(engine) as session:
        buyer = Buyer(
            last_name=last_name,
            first_name=first_name,
            middle_name=middle_name,
            phone=phone,
            passport_series=passport_series,
            passport_number=passport_number,
            passport_issued_by=passport_issued_by,
            passport_issued_date=passport_issued_date
        )
        session.add(buyer)
        session.commit()
        session.refresh(buyer)
        return buyer

def list_buyers() -> list[Buyer]:
    """
    Вывод списка покупателей
    :return: список покупателей
    """
    with Session(engine) as session:
        buyers = session.exec(select(Buyer)).all()
        return list(buyers)



def edit_buyer(id_buyer: int, new_last_name: Optional[str] = None, new_first_name: Optional[str] = None,
              new_middle_name: Optional[str] = None, new_phone: Optional[str] = None,
              new_passport_series: Optional[str] = None, new_passport_number: Optional[str] = None,
              new_passport_issued_by: Optional[str] = None, new_passport_issued_date: Optional[date] = None) -> Optional[Buyer]:
    """
    Редактирование покупателя
    :param id_buyer: идентификатор изменяемого покупателя
    :return: покупатель с изменениями
    """
    with Session(engine) as session:
        buyer = session.get(Buyer, id_buyer)
        if buyer:
            if new_last_name is not None:
                buyer.last_name = new_last_name
            if new_first_name is not None:
                buyer.first_name = new_first_name
            if new_middle_name is not None:
                buyer.middle_name = new_middle_name
            if new_phone is not None:
                buyer.phone = new_phone
            if new_passport_series is not None:
                buyer.passport_series = new_passport_series
            if new_passport_number is not None:
                buyer.passport_number = new_passport_number
            if new_passport_issued_by is not None:
                buyer.passport_issued_by = new_passport_issued_by
            if new_passport_issued_date is not None:
                buyer.passport_issued_date = new_passport_issued_date
            session.commit()
            session.refresh(buyer)
            return buyer
    return None

def del_buyer(id_buyer: int) -> bool:
    """
    Удаление покупателя
    :param id_buyer: идентификатор покупателя
    :return: True/False
    """
    with Session(engine) as session:
        buyer = session.get(Buyer, id_buyer)
        if buyer:
            session.delete(buyer)
            session.commit()
            return True
        return False

