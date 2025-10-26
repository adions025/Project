#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from src.globals import deco, app

"""
    Tools Modules
"""
from fastapi import status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from restutil.encoder import make_response
from restutil.operations import ResOperationType as resType
from restutil.result import ResData


class BaseService(object):
    """
        Class with methods for fixed returned structure
    """

    @deco.try_log
    def __init__(self):
        """
            Class constructor
        """
        self._date_pattern_short = '%Y-%m-%d'
        self._date_pattern_long = '%Y-%m-%dT%H:%M:%S.%fZ'

    @app.exception_handler(RequestValidationError)
    async def validation_error(request, exc):
        """
        Base Service application schema validation
        """
        result = ResData()
        field, message = exc.errors()[0]['loc'][1], exc.errors()[0]['msg']
        result.add_result(message=str(f'{field} - {message}'), res_type=resType.ERROR)
        return JSONResponse(make_response(result), status_code=status.HTTP_400_BAD_REQUEST)
