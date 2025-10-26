#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "adions025@gmail.com"

"""
    Api modules
"""
from src.module.dataaccess.service.jwt_service import JWTService

"""
    Tools Modules
"""
from fastapi import HTTPException
from fastapi import Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from restutil.result import ResData, ResOperationType as resType
from restutil.encoder import make_response

security = HTTPBearer()


async def verify_jwt(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Dependency that validates JWT in protected routes.
    Returns:
        If token invalid  returns HTTPException - 401
    """
    result = ResData()
    token = credentials.credentials
    payload = JWTService.verify_token(token)

    if payload is None:
        result.add_result("Invalid or expired token", res_type=resType.ERROR)
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=make_response(result))

    result.content = payload
    return result
