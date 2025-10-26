#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Api modules
"""
from src.globals import deco
from src.module.dataaccess.entity.subsequences import Subsequences
from src.module.dataaccess.service.base_service import BaseService

"""
    Tools Modules
"""
from restutil.result import ResData


class SubsequencesCreate(BaseService):
    """
        Service for interacting with the 'subsequences' collection in MongoDB.
    """

    def __init__(self):
        BaseService.__init__(self)
        self.__collection = "subsequences"
        self.db[self.__collection].create_index("subSequences", unique=True)

    @deco.try_log
    async def insert(self, entity: Subsequences) -> ResData:
        """
        Insert a Subsequences entity into the MongoDB collection.
        """
        document = entity.dict(by_alias=True, exclude_none=True)
        result = self.insert_one(self.__collection, document)
        return result
