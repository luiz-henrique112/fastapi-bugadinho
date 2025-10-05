from fastapi import FastAPI
from passlib.context import CryptContext
from dotenv import load_dotenv
import os
from fastapi.security import OAuth2PasswordBearer

load_dotenv()
secretKey = os.getenv("SECRET_KEY")
algorithm = os.getenv("ALGORITHM")
ATEM = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

app = FastAPI()
criptPW = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth = OAuth2PasswordBearer(tokenUrl="auth/login_form")

from auth import authRoute
app.include_router(authRoute)

from ordering import orderRoute
app.include_router(orderRoute)