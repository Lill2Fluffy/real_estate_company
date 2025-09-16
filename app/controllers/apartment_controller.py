from typing import Optional
from sqlmodel import Session, select
from app.db.database import engine
from app.models.apartment import Apartment
from decimal import Decimal

def create_apartment(address_data: str, rooms_data: int, price_data: Decimal, metro_data: Optional[str] = None, 
                 phone_data: Optional[str] = None, total_area_data: Optional[float] = None,
                 useful_area_data: Optional[float] = None, floor_data: Optional[int] = None,
                 building_type_data: Optional[str] = None, district_data: Optional[str] = None) -> Optional[Apartment]:
    """
    Добавление квартиры
    :return: информация о добавленной квартире
    """
    with Session(engine) as session:
        apartment = Apartment(
            address=address_data,
            rooms=rooms_data,
            price=price_data,
            metro=metro_data,
            phone=phone_data,
            total_area=total_area_data,
            useful_area=useful_area_data,
            floor=floor_data,
            building_type=building_type_data,
            district=district_data
        )
        session.add(apartment)
        session.commit()
        session.refresh(apartment)
        return apartment

def list_apartments() -> list[Apartment]:
    """
    Вывод списка квартир
    :return: список квартир
    """
    with Session(engine) as session:
        apartments = session.exec(select(Apartment)).all()
        return list(apartments)



def edit_apartment(id_apartment: int, new_address: Optional[str] = None, new_rooms: Optional[int] = None,
                  new_price: Optional[Decimal] = None, new_metro: Optional[str] = None,
                  new_phone: Optional[str] = None, new_total_area: Optional[float] = None,
                  new_useful_area: Optional[float] = None, new_floor: Optional[int] = None,
                  new_building_type: Optional[str] = None, new_district: Optional[str] = None) -> Optional[Apartment]:
    """
    Редактирование квартиры
    :param id_apartment: идентификатор изменяемой квартиры
    :return: квартира с изменениями
    """
    with Session(engine) as session:
        apartment = session.get(Apartment, id_apartment)
        if apartment:
            if new_address is not None:
                apartment.address = new_address
            if new_rooms is not None:
                apartment.rooms = new_rooms
            if new_price is not None:
                apartment.price = new_price
            if new_metro is not None:
                apartment.metro = new_metro
            if new_phone is not None:
                apartment.phone = new_phone
            if new_total_area is not None:
                apartment.total_area = new_total_area
            if new_useful_area is not None:
                apartment.useful_area = new_useful_area
            if new_floor is not None:
                apartment.floor = new_floor
            if new_building_type is not None:
                apartment.building_type = new_building_type
            if new_district is not None:
                apartment.district = new_district
            session.commit()
            session.refresh(apartment)
            return apartment
    return None

def del_apartment(id_apartment: int) -> bool:
    """
    Удаление квартиры
    :param id_apartment: идентификатор квартиры
    :return: True/False
    """
    with Session(engine) as session:
        apartment = session.get(Apartment, id_apartment)
        if apartment:
            session.delete(apartment)
            session.commit()
            return True
        return False

def search_apartments_by_criteria(**criteria):
    """Поиск квартир по критериям"""
    try:
        with Session(engine) as session:
            query = select(Apartment)
            
            if criteria.get('district'):
                query = query.where(Apartment.district == criteria['district'])
            if criteria.get('min_price'):
                query = query.where(Apartment.price >= criteria['min_price'])
            if criteria.get('max_price'):
                query = query.where(Apartment.price <= criteria['max_price'])
            if criteria.get('rooms'):
                query = query.where(Apartment.rooms == criteria['rooms'])
                
            result = session.exec(query)
            return list(result.all())
    except:
        return []