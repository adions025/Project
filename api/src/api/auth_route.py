#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from typing import Callable

"""
    Api modules
"""
from src.module.application.service.auth_service import AuthApplicationService
from src.globals import deco, default_responses

"""
    Tools modules
"""
from restutil.encoder import make_response
from fastapi import status
from fastapi.responses import JSONResponse
from fastapi.routing import APIRouter

router = APIRouter()


class Auth(Callable):
    """
    Controller class for authentication endpoints.

    Provides endpoints related to JWT token generation for API authentication.
    """

    def __init__(self) -> None:
        """
        Constructor (not required to initialize attributes at the moment).
        """
        pass

    @router.post("/token", status_code=status.HTTP_200_OK, responses=default_responses)
    @deco.try_log
    async def post():
        """
        Issue a new JWT token valid for 10 minutes.

        It returns a signed JWT to be used in protected
        routes as a Bearer.

        Example response:
        {
            "content": {
                "access_token": "<token>",
                "token_type": "bearer"
            },
            "result_operations": [...]
        }
        """
        result = await AuthApplicationService().generate_token()
        return JSONResponse(content=make_response(result), status_code=status.HTTP_200_OK)
