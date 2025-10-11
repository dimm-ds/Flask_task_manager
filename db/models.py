from flask_login import UserMixin

from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base


Base = declarative_base()

class Agent(Base, UserMixin):

    __tablename__ = 'Agents'

    id = Column(Integer, primary_key=True)
    agent_name = Column(String(length=50), unique=True, nullable=False)
    phone = Column(String(length=50), unique=True, nullable=False)
    email = Column(String(length=50), unique=True, nullable=False)
    access_level = Column(String(length=20), nullable=False)



    def __repr__(self):
        return f'Информация об агенте:<br>' \
               f'Кодовое имя - {self.agent_name}<br>' \
               f'Номер телефона - {self.phone}<br>' \
               f'Почта - {self.email}<br>' \
               f'Уровень доступа {self.access_level}'