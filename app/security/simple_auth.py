from typing import Optional
from sqlmodel import Session, select
from app.db.database import engine
from app.models.user import User
from datetime import date
from argon2 import PasswordHasher, exceptions as argon2_exceptions

def add_user(username_data: str, email_data: str, birth_date_data: Optional[date] = None, password: str = "") -> Optional[User]:
    """
    Регистрация пользователя
    :param username_data: имя пользователя
    :param email_data: почта пользователя
    :param birth_date_data: дата рождения пользователя
    :param password: пароль пользователя
    :return: информация о добавленном пользователе
    """
    ph = PasswordHasher()
    hash_pass = ph.hash(password)
    
    with Session(engine) as session:
        statement = select(User).where(User.email == email_data)
        existing_user = session.exec(statement).first()
        
        if existing_user is None:
            age = None
            if birth_date_data:
                today = date.today()
                age = today.year - birth_date_data.year - ((today.month, today.day) < (birth_date_data.month, birth_date_data.day))
            
            user = User(
                username=username_data, 
                email=email_data, 
                age=age,
                password_hash=hash_pass
            )
            session.add(user)
            session.commit()
            session.refresh(user)
            return user
        else:
            return None

def authenticate_user(email: str, password: str) -> Optional[User]:
    """
    Авторизация пользователя по email и паролю.
    Возвращает пользователя, если пароль верный, иначе None
    """
    ph = PasswordHasher()
    with Session(engine) as session:
        statement = select(User).where(User.email == email)
        user = session.exec(statement).first()
        if user is None:
            return None
        try:
            ph.verify(user.password_hash, password)
            return user
        except argon2_exceptions.VerifyMismatchError:
            return None









