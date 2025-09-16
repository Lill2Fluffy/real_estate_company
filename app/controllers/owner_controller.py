from typing import Optional
from sqlmodel import Session, select
from app.db.database import engine
from app.models.owner_apartment import Owner
from datetime import date

def create_owner(last_name_data: str, first_name_data: str, middle_name_data: str,
                phone_data: Optional[str] = None, passport_series_data: Optional[str] = None,
                passport_number_data: Optional[str] = None, passport_issued_by_data: Optional[str] = None,
                passport_issued_date_data: Optional[date] = None) -> Optional[Owner]:
    """
    Добавление владельца
    :return: информация о добавленном владельце
    """
    with Session(engine) as session:
        owner = Owner(
            last_name=last_name_data,
            first_name=first_name_data,
            middle_name=middle_name_data,
            phone=phone_data,
            passport_series=passport_series_data,
            passport_number=passport_number_data,
            passport_issued_by=passport_issued_by_data,
            passport_issued_date=passport_issued_date_data
        )
        session.add(owner)
        session.commit()
        session.refresh(owner)
        return owner

def list_owners() -> list[Owner]:
    """
    Вывод списка владельцев
    :return: список владельцев
    """
    with Session(engine) as session:
        owners = session.exec(select(Owner)).all()
        return list(owners)



def edit_owner(id_owner: int, new_last_name: Optional[str] = None, new_first_name: Optional[str] = None,
              new_middle_name: Optional[str] = None, new_phone: Optional[str] = None,
              new_passport_series: Optional[str] = None, new_passport_number: Optional[str] = None,
              new_passport_issued_by: Optional[str] = None, new_passport_issued_date: Optional[date] = None) -> Optional[Owner]:
    """
    Редактирование владельца
    :param id_owner: идентификатор изменяемого владельца
    :return: владелец с изменениями
    """
    with Session(engine) as session:
        owner = session.get(Owner, id_owner)
        if owner:
            if new_last_name is not None:
                owner.last_name = new_last_name
            if new_first_name is not None:
                owner.first_name = new_first_name
            if new_middle_name is not None:
                owner.middle_name = new_middle_name
            if new_phone is not None:
                owner.phone = new_phone
            if new_passport_series is not None:
                owner.passport_series = new_passport_series
            if new_passport_number is not None:
                owner.passport_number = new_passport_number
            if new_passport_issued_by is not None:
                owner.passport_issued_by = new_passport_issued_by
            if new_passport_issued_date is not None:
                owner.passport_issued_date = new_passport_issued_date
            session.commit()
            session.refresh(owner)
            return owner
    return None

def del_owner(id_owner: int) -> bool:
    """
    Удаление владельца
    :param id_owner: идентификатор владельца
    :return: True/False
    """
    with Session(engine) as session:
        owner = session.get(Owner, id_owner)
        if owner:
            session.delete(owner)
            session.commit()
            return True
        return False