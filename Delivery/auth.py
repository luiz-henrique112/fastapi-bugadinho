from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import sessionmaker, Session
from model import User, db
from dependencies import start_session, tokenVerification
from main import criptPW, algorithm, secretKey, ATEM
from schemas import UserSchema, LoginSchema
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordRequestForm


authRoute = APIRouter(prefix="/auth", tags=["auth"])
def userAuth(email, password, session):
   usuario = session.query(User).filter(User.email == email).first()

   if not usuario:
      return False
   elif not criptPW.verify(password, User.password):
      return False
   
   return usuario

def createToken(userID, timeToken=timedelta(minutes=ATEM)):
   ed = datetime.now(timezone.utc) + timeToken
   WHOandWHEN = {"sub":str(userID), "exp":ed}
   token = jwt.encode(WHOandWHEN, secretKey, algorithm)
   return token

@authRoute.get("/")

async def auth():
   
   return {"mensagem" : "qualquer"}

@authRoute.post("/create-account")
async def create_account(user_schema:UserSchema, session1:Session=Depends(start_session)):
   usuario = session1.query(User).filter(User.email == user_schema.email).first()

   if usuario:
      raise HTTPException(status_code=400,detail="email already registered")
   else:
      password_cripted = criptPW.hash(user_schema.password)
      newUser = User(user_schema.name, user_schema.email, password_cripted)
      session1.add(newUser)
      session1.commit()
      return {"mensagem":"new user registered"}

@authRoute.post("/login")
async def login(login_schema:LoginSchema, session: Session=Depends(start_session)):
   usuario = userAuth(login_schema.email, login_schema.password, session)

   if not usuario:
      raise HTTPException(status_code=400,detail="user not found or wrong password")
   else:
      accessToken = createToken(usuario.userID)
      refreshToken = createToken(usuario.userID, timeToken=timedelta(days=3))
      return {"accessToken": accessToken, "refresh_token":refreshToken, "token_type": "Bearer"}
   
@authRoute.get("/refresh")
def getRefreshedToken(userID:User=Depends(tokenVerification)):
   accessToken = createToken(userID.id)
   return {"accessToken": accessToken, "token_type": "Bearer"}


@authRoute.post("/login_form")
async def login_form(formData:OAuth2PasswordRequestForm=Depends(), session: Session=Depends(start_session)):
   usuario = userAuth(formData.username, formData.password, session)

   if not usuario:
      raise HTTPException(status_code=400,detail="user not found or wrong password")
   else:
      accessToken = createToken(usuario.userID)
      return {"accessToken": accessToken, "token_type": "Bearer"}

