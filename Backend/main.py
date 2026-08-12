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
from dotenv import load_dotenv,dotenv_values
load_dotenv()

from fastapi import Body, Depends, FastAPI
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from database import Base, engine, SessionLocal
from models.user import User
from schemas.user_request import UserRequest
from sqlalchemy import create_engine, Column, Integer, String, text
import models
from passlib.context import CryptContext

from routers import auth, user_actions, friends, ws,chats,generation
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

fe_url = os.getenv("FE_URL", "http://localhost:3000")
origins = [fe_url] if fe_url else ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(user_actions.router)
app.include_router(friends.router)
app.include_router(ws.router) 
# app.include_router(chats.router)
app.include_router(generation.router)