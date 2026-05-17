from passlib.context import CryptContext
import uuid
from datetime import datetime, timedelta
from typing import Any, Dict
from jose import jwt, JWTError, ExpiredSignatureError
from fastapi import HTTPException, status
from src.app.Core.config import settings

psw_context= CryptContext(schemes= "bcrypt", deprecated= "auto")

def hash_password(password: str) -> str:
    return psw_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return psw_context.verify(plain_password, hashed_password)

def create_accesse_token(subjuct: str) -> str:

    expair= datetime.utcnow() + timedelta(minutes= settings.ACCESS_TOKEN_EXPAIR_MINUTES)
    jti= str(uuid.uuid4())
    payload= {"sub": str(subjuct), "exp": expair, "jti": jti}

    return jwt.encode(payload, settings.SECRET_KEY, algorithm= settings.JWT_ALGORITHM)

def create_refresh_token(data: Dict[str, Any], expires_delta: timedelta= None) -> str:

    if isinstance(data, str):
        payload = {"sub": data}
    else:
        payload = data.copy()

    #jti= str(uuid.uuid4())
    expair= datetime.utcnow() + (expires_delta or timedelta(days= 7))
    payload.update({"exp": expair.timestamp()})

    return jwt.encode(payload, settings.ENCRYPT_KEY, algorithm= settings.JWT_ALGORITHM)

def decode_token(token: str, refresh: bool= False, allow_expair: bool= False) -> Dict[str, Any]:

    secrate= settings.ENCRYPT_KEY if refresh else settings.SECRET_KEY
    try:
        return jwt.decode(
            token,
            secrate,
            algorithms= [settings.JWT_ALGORITHM],
            options= {"verify_expair": not allow_expair}
        )
    except ExpiredSignatureError:
        if allow_expair:
            return jwt.decode(
                token,
                secrate,
                algorithms= [settings.JWT_ALGORITHM],
                options= {"verify_expair": False}
            )
        raise HTTPException(status_code= 401, detail= "token expair")
    except JWTError:
        raise HTTPException(status_code= 402, detail= "invalid token")
