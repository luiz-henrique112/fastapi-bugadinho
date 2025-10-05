from sqlalchemy.orm import sessionmaker, Session
from fastapi import Depends, HTTPException
from model import db
from main import secretKey, algorithm, ATEM, oauth
from jose import jwt, JWTError
from model import User

def start_session():
   try:
      session = sessionmaker(bind=db)
      session1 = session()
      yield session1
   finally:
      session1.close()

def tokenVerification(token:str=Depends(oauth), session:Session=Depends(start_session)):
   try:
      decoding = jwt.decode(token, secretKey, algorithm)
      userID = int(decoding.get("sub"))
   except JWTError:
      raise HTTPException(status_code=401, detail="Invalid token")
   
   user = session.query(User).filter(User.id == userID).first()
   
   if not user:
      raise HTTPException(status_code=401, detail="Invalid user")
      
   return user

