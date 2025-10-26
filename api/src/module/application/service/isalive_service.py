#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Api modules
"""
from src.globals import deco

"""
    Tools Modules
"""
from restutil.result import ResData
from restutil.operations import ResOperationType as resType


class IsAliveApplication(object):
    """
        Class proxy IsAlive.
    """

    def __init__(self):
        """
            Constructor
        """
        pass

    @deco.try_log
    async def get(self) -> ResData:
        """
            Public method for test if api is alive.
            return ResData
        """
        result = ResData()
        result.content = True
        result.add_result(message="This api is alive", res_type=resType.SUCCESS)
        return result
