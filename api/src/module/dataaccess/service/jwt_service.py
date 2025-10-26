#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from datetime import datetime, timedelta
from typing import Optional

"""
    Api modules
"""
from src.globals import config_dict

"""
    Tools modules
"""
import jwt


class JWTService:
    """
    Service for creating and validating JWT tokens.
    """

    @staticmethod
    def create_token(data: dict) -> str:
        """
        Create a JWT token with expiration defined in Security config.
        """
        secret_key = config_dict.Security.SECRET_KEY.get()
        algorithm = config_dict.Security.ALGORITHM.get()
        expire_minutes = config_dict.Security.TOKEN_EXPIRE_MINUTES.get()

        expire = datetime.utcnow() + timedelta(minutes=int(expire_minutes))
        payload = {**data, "exp": expire}

        return jwt.encode(payload, secret_key, algorithm=algorithm)

    @staticmethod
    def verify_token(token: str) -> Optional[dict]:
        """
        Verify JWT token validity and expiration.
        Returns payload if valid, None if invalid or expired.
        """
        secret_key = config_dict.Security.SECRET_KEY.get()
        algorithm = config_dict.Security.ALGORITHM.get()

        try:
            return jwt.decode(token, secret_key, algorithms=[algorithm])
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            return None
