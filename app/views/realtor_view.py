

def input_realtor_data():
    """Ввод данных нового риэлтора"""
    print("\n=== Добавление риэлтора ===")
    
    return {
        'last_name': input("Фамилия: "),
        'first_name': input("Имя: "),
        'middle_name': input("Отчество: "),
        'phone': input("Телефон (можно пропустить): ") or None
    }
