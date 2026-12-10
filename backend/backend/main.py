
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from uuid import uuid4
from datetime import datetime, timezone
from hashlib import sha256
import secrets

app = FastAPI(
    title="NEON//CASINO API",
    version="1.0.0"
)

# Временное хранилище для разработки
users = {}
sessions = {}

START_BALANCE = 10000


class RegisterRequest(BaseModel):
    username: str
    password: str


class LoginRequest(BaseModel):
    username: str
    password: str


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = sha256((salt + password).encode()).hexdigest()
    return salt + ":" + digest


def verify_password(password: str, stored: str) -> bool:
    salt, digest = stored.split(":")
    return sha256((salt + password).encode()).hexdigest() == digest


@app.get("/")
def home():
    return {
        "project": "NEON//CASINO",
        "status": "online",
        "mode": "development",
        "real_money": False
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/register")
def register(data: RegisterRequest):
    username = data.username.strip().lower()

    if len(username) < 3 or len(data.password) < 10:
        raise HTTPException(400, "Invalid credentials")

    if username in users:
        raise HTTPException(409, "Username already exists")

    users[username] = {
        "password": hash_password(data.password),
        "balance": START_BALANCE
    }

    return {
        "message": "Account created",
        "balance": START_BALANCE
    }


@app.post("/login")
def login(data: LoginRequest):
    username = data.username.strip().lower()
    user = users.get(username)

    if not user or not verify_password(
        data.password, user["password"]
    ):
        raise HTTPException(401, "Invalid login")

    token = secrets.token_urlsafe(32)
    sessions[token] = username

    return {"access_token": token, "token_type": "bearer"}


@app.get("/account")
def account(token: str):
    username = sessions.get(token)

    if not username:
        raise HTTPException(401, "Unauthorized")

    return {
        "username": username,
        "balance": users[username]["balance"]
    }


@app.get("/games")
def games():
    return {
        "games": [
            {"id": "slots", "name": "Neon Slots"},
            {"id": "roulette", "name": "Neon Roulette"},
            {"id": "blackjack", "name": "Neon Blackjack"}
        ],
        "currency": "DEMO_CREDITS"
    }
