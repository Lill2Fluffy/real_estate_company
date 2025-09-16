
from decimal import Decimal

def input_apartment_data():
    """Ввод данных новой квартиры"""
    print("\n=== Добавление квартиры ===")
    
    address = input("Адрес: ")
    rooms = int(input("Комнат: "))
    price = Decimal(input("Цена: "))
    district = input("Район (можно пропустить): ") or None
    
    return {
        'address': address,
        'rooms': rooms,
        'price': price,
        'district': district
    }

def input_apartment_search_criteria():
    """Ввод критериев поиска квартир"""
    print("\n=== Поиск квартир ===")
    criteria = {}
    
    district = input("Район (можно пропустить): ")
    if district:
        criteria['district'] = district
        
    rooms = input("Комнат (можно пропустить): ")
    if rooms:
        criteria['rooms'] = int(rooms)
        
    min_price = input("Мин. цена (можно пропустить): ")
    if min_price:
        criteria['min_price'] = Decimal(min_price)
        
    max_price = input("Макс. цена (можно пропустить): ")
    if max_price:
        criteria['max_price'] = Decimal(max_price)
    
    return criteria

def display_apartment_search_results(apartments):
    """Показать найденные квартиры"""
    if not apartments:
        print("❌ Квартиры не найдены")
        return
    
    print(f"\n✅ Найдено: {len(apartments)} квартир")
    for apt in apartments:
        print(f"ID: {apt.id}, Адрес: {apt.address}, Комнат: {apt.rooms}, Цена: {apt.price}")

def input_buyer_data():
    """Ввод данных покупателя"""
    print("\n=== Добавление покупателя ===")
    
    return {
        'last_name': input("Фамилия: "),
        'first_name': input("Имя: "),
        'middle_name': input("Отчество: "),
        'phone': input("Телефон (можно пропустить): ") or None
    }