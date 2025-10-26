#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
import json

"""
    Api modules
"""
from src.globals import deco
from src.module.dataaccess.entity.subsequences import Subsequences

"""
    Tools Modules
"""
from restutil.result import ResData


class SubsequencesMapper(object):
    """
        Class with methods used to map data for Subsequences entity.
    """

    @deco.try_log
    async def dict_to_entity(self, data: dict) -> ResData:
        """
        Converts the logic into a Subsequences entity.
        """
        result = ResData()

        if data:
            substr = json.dumps(data["subSequences"], sort_keys=True)
            entity = Subsequences(subSequences=substr,
                                  createdAt=data["createdDate"])
            result.content = entity

        return result
