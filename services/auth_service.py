# -*- coding: utf-8 -*-
import hashlib
from services.athena_service import run_query


def hash_password(password: str) -> str:
    """Genera hash SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()


def autenticar_usuario(username: str, password: str):
    password_hash = hash_password(password)

    query = f"""
    SELECT username, rol
    FROM crgp_db.usuarios_app
    WHERE username = '{username}'
      AND password_hash = '{password_hash}'
      AND activo = true
    """

    df = run_query(query)

    if df.empty:
        return None

    return {
        "username": df.iloc[0]["username"],
        "rol": df.iloc[0]["rol"]
    }


