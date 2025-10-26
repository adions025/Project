#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Api modules
"""
from src.globals import deco
from src.module.application.service.base_service import BaseService
from src.module.dataaccess.service.jwt_service import JWTService

"""
    Tools Modules
"""
from restutil.result import ResData
from restutil.result import ResOperationType as resType


class AuthApplicationService(BaseService):
    """
    Application layer service for handling JWT authentication.
    """

    @deco.try_log
    def __init__(self):
        """
        Initializes the AuthApplicationService.
        """
        BaseService.__init__(self)

    @deco.try_log
    async def generate_token(self) -> ResData:
        """
        Generates a new JWT token and wraps the result in a ResData object.
        This method acts as the application-level entry point for authentication.

        Returns:
            ResData: Object
        """
        result = ResData()
        token = JWTService.create_token({"sub": "datend-client"})
        result.content = {"access_token": token, "token_type": "bearer"}
        result.add_result(message="Token generated successfully", res_type=resType.SUCCESS)
        return result
