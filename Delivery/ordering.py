from fastapi import APIRouter, Depends
from sqlalchemy.orm import sessionmaker
from model import Order, db
from dependencies import start_session
from schemas import OrderSchema

orderRoute = APIRouter(prefix="/order", tags=["order"])
@orderRoute.get("/")

async def auth():
   """AUTHENTICATION"""
   return {"mensagem" : "qualquer"}

@orderRoute.post("/ordering")
async def create_account(order_schema:OrderSchema, session1=Depends(start_session)):
      newOrder = Order(userID=order_schema.userID)
      session1.add(newOrder)
      session1.commit()
      return {"mensagem":"new order registered"}