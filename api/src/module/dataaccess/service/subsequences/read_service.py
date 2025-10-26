#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Api modules
"""
from src.globals import deco
from src.module.dataaccess.service.base_service import BaseService
from src.module.dataaccess.mapper.subsequences_mapper import SubsequencesReadMapper

"""
    Tools Modules
"""
from restutil.operations import ResOperationType as resType
from restutil.result import ResData


class SubsequencesRead(BaseService):
    """
        Service for interacting with the 'subsequences' collection in MongoDB.
    """

    def __init__(self):
        BaseService.__init__(self)
        self.__collection = "subsequences"

    @deco.try_log
    async def read(self, limit: int = 10) -> ResData:
        """
        Retrieve all subsequences, ordered by length of the original sequence,
        and dynamically add the 'sequence' field (the last subSequence).
        """
        result = ResData()
        mapper = SubsequencesReadMapper()
        docs = self.find(self.__collection, {}, {"_id": 0, "subSequences": 1})
        if docs.has_errors:
            return docs

        mapped_result = await mapper.entities_to_domain_list(docs.content)
        if mapped_result.has_errors or not mapped_result.content:
            return mapped_result

        res = mapped_result.content
        result.content = sorted(res, key=lambda d: (len(d["sequence"]), d["sequence"]))[:limit]
        result.add_result(message="Subsequences read successfully", res_type=resType.SUCCESS)
        return result

    @deco.try_log
    async def read_by_filters(self, filters: object) -> ResData:
        """
        Not supported
        Args:
            filters:

        Returns:

        """
        result = ResData()
        result.add_result(message="Not supported", res_type=resType.ERROR)
        return result
