from sqlalchemy import create_engine, Column, String, Boolean, Integer, Float, ForeignKey
from sqlalchemy.orm import declarative_base

db = create_engine("sqlite:///banco.db")
Base = declarative_base()

class User(Base):
   __tablename__ = "users"
   id = Column("id", Integer, primary_key=True, autoincrement=True)
   name = Column("name", String)
   email = Column("email", String)
   password = Column("password", String)
   isAdmin = Column("isAdmin", Boolean, default=False)

   def __init__(self, name, email, password, isAdmin=False):
      self.name = name
      self.email = email
      self.password = password
      self.isAdmin = isAdmin


class Order(Base):
   __tablename__ = "orders"
   id = Column("id", Integer, primary_key=True, autoincrement=True)
   userID = Column("userID", ForeignKey("users.id"))
   status = Column("status", String)
   price = Column("price", Float)

   def __init__(self, userID, status="PENDENTE", price=0.00):
      self.userID = userID
      self.status = status
      self.price = price


class Menu(Base):
   __tablename__ = "menu"
   id = Column("id", Integer, primary_key=True, autoincrement=True)
   quantity = Column("quantity", Integer, default=1)
   size = Column("size", String)
   flavor = Column("flavor", String)
   price_u = Column("price_u", Float)
   orders_id = Column("orders_id", ForeignKey("orders.id"))

   def __init__(self, quantity, size, flavor, price_u, orders_id):
      self.quantity = quantity
      self.size = size
      self.flavor = flavor
      self.price_u = price_u
      self.orders_id = orders_id