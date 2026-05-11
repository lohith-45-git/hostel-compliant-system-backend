from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from jose import jwt, JWTError

oauth2_scheme = HTTPBearer()

SECRET_KEY = "secret"
ALGORITHM = "HS256"


def get_current_user(credentials=Depends(oauth2_scheme)):

    token = credentials.credentials

    credentials_exception = HTTPException(
        status_code=401,
        detail="Invalid token"
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("username")

        if username is None:
            raise credentials_exception

        return {
            "username": username,
            "role": payload.get("role")
        }

    except JWTError:
        raise credentials_exception