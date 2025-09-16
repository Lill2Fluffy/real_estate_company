from app.controllers.realtor_controller import create_realtor, del_realtor
from app.controllers.apartment_controller import search_apartments_by_criteria
from app.controllers.buyer_controller import create_buyer, del_buyer
from app.views.realtor_view import input_realtor_data
from app.views.apartment_views import input_apartment_data, input_apartment_search_criteria, display_apartment_search_results, input_buyer_data
from app.security.simple_auth import add_user, authenticate_user
from app.db.database import init_db

def main():
    try:
        init_db()
    except:
        print("⚠️ БД недоступна")
    
    while True:
        print("РИЭЛТОРСКАЯ КОМПАНИЯ")
        print("1. Добавить риэлтора")
        print("2. Удалить риэлтора")
        print("3. Поиск квартир")
        print("4. Добавить покупателя")
        print("5. Удалить покупателя")
        print("6. Регистрация")
        print("7. Авторизация")
        print("8. Выход")
        
        choice = input("\nВыбор: ")
        
        try:
            if choice == "1":
                data = input_realtor_data()
                result = create_realtor(**data)
                print(" Добавлен" if result else " Ошибка")
            elif choice == "2":
                id = int(input("ID риэлтора: "))
                if input("Удалить? (да/нет): ") == "да":
                    result = del_realtor(id)
                    print("Удален" if result else " Ошибка")
            elif choice == "3":
                criteria = input_apartment_search_criteria()
                apartments = search_apartments_by_criteria(**criteria)
                display_apartment_search_results(apartments)
            elif choice == "4":
                data = input_buyer_data()
                result = create_buyer(**data)
                print(" Добавлен" if result else " Ошибка")
            elif choice == "5":
                id = int(input("ID покупателя: "))
                if input("Удалить? (да/нет): ") == "да":
                    result = del_buyer(id)
                    print(" Удален" if result else " Ошибка")
            elif choice == "6":
                username = input("Логин: ")
                email = input("Почта: ")
                pwd = input("Пароль: ")
                if username and email and pwd:
                    result = add_user(username, email, password=pwd)
                    print("✅ Пользователь зарегистрирован" if result else "❌ Ошибка регистрации")
            elif choice == "7":
                email = input("Почта: ")
                pwd = input("Пароль: ")
                if email and pwd:
                    result = authenticate_user(email, pwd)
                    print("✅ Авторизация успешна" if result else "❌ Неверные данные")
            elif choice == "8":
                break
            else:
                print(" Неверный выбор")
        except Exception as e:
            print(f" Ошибка: {e}")

if __name__ == "__main__":
    main()