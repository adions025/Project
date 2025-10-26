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
from src.module.application.service.subsequences_service import SubsequencesApplication
from src.module.business.subsequences_business import SequenceIn
from src.globals import deco, default_responses

"""
    Tools Modules
"""
from src.api.security import verify_jwt
from fastapi.responses import JSONResponse
from fastapi import status, Depends, APIRouter
from restutil.encoder import make_response
from restutil.result import ResData

router = APIRouter()


class SubsequencesProduct(Callable):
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

    @router.post('', dependencies=[Depends(verify_jwt)], responses=default_responses)
    @deco.try_log
    async def post(params: SequenceIn):
        """
            Generate all possible subsequences from a given product list.
        """
        result: ResData = await SubsequencesApplication().post(kwargs=params.dict())
        if result.has_errors:
            return JSONResponse(content=make_response(result), status_code=status.HTTP_400_BAD_REQUEST)

        return JSONResponse(content=make_response(result), status_code=status.HTTP_200_OK)

    @router.get('', dependencies=[Depends(verify_jwt)], responses=default_responses)
    @deco.try_log
    async def get():
        """
            Get the latest 10 subsequences ordered by creation date (descending).
        """
        result = await SubsequencesApplication().get()

        if result.has_errors:
            return JSONResponse(content=make_response(result), status_code=status.HTTP_400_BAD_REQUEST)

        return JSONResponse(content=make_response(result), status_code=status.HTTP_200_OK)
