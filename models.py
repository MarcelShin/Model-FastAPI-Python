from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base

db = create_engine('sqlite:///banco.db')
Base = declarative_base()

class User(Base): # User Table
    __tablename__ = 'user_table'
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    name = Column("name", String, nullable=False)
    email = Column("email", String, nullable=False)
    password = Column("password", String, nullable=False)
    active = Column("active", Boolean)
    admin = Column("admin", Boolean, Default=False)

    def __init__(self, name, email, password, active=True, admin=False):
        self.name = name
        self.email = email
        self.password = password
        self.active = active
        self.admin = admin


class Order(Base): # Order Table
    __tablename__ = 'order_table'
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String, nullable=False) # Pendente, Finalizado ou Cancelado
    user = Column("user", ForeignKey('user.id'))
    price = Column("price", Float, nullable=False)

    def __init__(self, status, user, price):
        self.status = status
        self.user = user
        self.price = price