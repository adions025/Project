#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from typing import Callable
from src.globals import deco

"""
    Api modules
"""
from src.module.business.schemas.response.response_result import ResponseResult
from src.module.application.service.isalive_service import IsAliveApplication

"""
    Tools Modules
"""
from fastapi.responses import JSONResponse
from fastapi.routing import APIRouter
from fastapi import status
from restutil.encoder import make_response

router = APIRouter()


class IsAlive(Callable):
    """[summary]

    Args:
        Callable ([type]): [description]

    Returns:
        [type]: [description]
    """

    def __init__(self) -> None:
        """
            Constructor
        """
        pass

    @router.get('', response_model=ResponseResult, status_code=status.HTTP_200_OK)
    @deco.try_log
    async def get():
        """
            Get verb used for test if the API is Alive.
        """
        result = await IsAliveApplication().get()
        return JSONResponse(content=make_response(result), status_code=200)
