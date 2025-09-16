from sqlmodel import SQLModel, create_engine, Session
import os
from dotenv import load_dotenv

load_dotenv() 

DB_USER = os.getenv("DB_USER", 'postgres')
DB_PASSWORD = os.getenv("DB_PASSWORD", 'root')
DB_HOST = os.getenv("DB_HOST", 'localhost')
DB_PORT = os.getenv("DB_PORT", 5432)
DB_NAME = os.getenv("DB_NAME", 'real_state_company')

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL, echo=True) 

def init_db():
    """
    Инициализация базы данных и создание всех таблиц
    """
    print(DATABASE_URL)
    SQLModel.metadata.create_all(engine)

def get_session():
    """
    Возврат объектов сессии туда, откуда сессия была вызвана
    :return:
    """
    with Session(engine) as session:
        yield session

