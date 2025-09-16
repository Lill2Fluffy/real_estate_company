
from typing import Optional
from sqlmodel import Session, select
from app.db.database import engine
from app.models.realtor import Realtor

def create_realtor(last_name: str, first_name: str, middle_name: str,
                  phone: Optional[str] = None) -> Optional[Realtor]:
    """
    Добавление риэлтора
    :return: информация о добавленном риэлторе
    """
    with Session(engine) as session:
        realtor = Realtor(
            last_name=last_name,
            first_name=first_name,
            middle_name=middle_name,
            phone=phone
        )
        session.add(realtor)
        session.commit()
        session.refresh(realtor)
        return realtor

def list_realtors() -> list[Realtor]:
    """
    Вывод списка риэлторов
    :return: список риэлторов
    """
    with Session(engine) as session:
        realtors = session.exec(select(Realtor)).all()
        return list(realtors)



def edit_realtor(id_realtor: int, new_last_name: Optional[str] = None, new_first_name: Optional[str] = None,
                new_middle_name: Optional[str] = None, new_phone: Optional[str] = None) -> Optional[Realtor]:
    """
    Редактирование риэлтора
    :param id_realtor: идентификатор изменяемого риэлтора
    :return: риэлтор с изменениями
    """
    with Session(engine) as session:
        realtor = session.get(Realtor, id_realtor)
        if realtor:
            if new_last_name is not None:
                realtor.last_name = new_last_name
            if new_first_name is not None:
                realtor.first_name = new_first_name
            if new_middle_name is not None:
                realtor.middle_name = new_middle_name
            if new_phone is not None:
                realtor.phone = new_phone
            session.commit()
            session.refresh(realtor)
            return realtor
    return None

def del_realtor(id_realtor: int) -> bool:
    """
    Удаление риэлтора
    :param id_realtor: идентификатор риэлтора
    :return: True/False
    """
    with Session(engine) as session:
        realtor = session.get(Realtor, id_realtor)
        if realtor:
            session.delete(realtor)
            session.commit()
            return True
        return False

