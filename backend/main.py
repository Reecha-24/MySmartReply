"""
1.Signup (/signup)->post
2.List of users (/users) ->get
3.fetch user (/users/{id}) ->get
4.login (/login)->post
5. logout( /logout)->post
6.update user(/users/{id})->put 
7.delete user (/users/{id})->delete
"""

import os
import string
from dotenv import load_dotenv, dotenv_values
load_dotenv()

from fastapi import Body, Depends, FastAPI, APIRouter
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from database import Base, engine, SessionLocal
from models.user import User
from schemas.user_request import UserRequest
from sqlalchemy import create_engine, Column, Integer, String, text
import models

from routers import auth, user_actions, friends, ws, chats, generation
from fastapi.middleware.cors import CORSMiddleware

#secret_key=yfr45!2Df6
app = FastAPI()

fe_url = os.getenv("FE_URL", "http://localhost:3000")
origins = [fe_url] if fe_url else ["*"]
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
            allow_headers=["*"],
)

# Parent router - everything mounted on this gets an /api prefix.
api_router = APIRouter(prefix="/api")


@api_router.get("/health")
async def health_check():
    return {"status": "healthy"}


Base.metadata.create_all(bind=engine)

api_router.include_router(auth.router)
api_router.include_router(user_actions.router)
api_router.include_router(friends.router)
api_router.include_router(ws.router)
api_router.include_router(chats.router)
api_router.include_router(generation.router)

app.include_router(api_router)