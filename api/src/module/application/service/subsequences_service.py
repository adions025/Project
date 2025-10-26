#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Api modules
"""
from src.globals import deco
from src.module.application.mapper.subsequences_mapper import SubsequencesMapper
from src.module.application.service.base_service import BaseService
from src.module.business.logic.subsequences_logic import SubsequencesLogic
from src.module.dataaccess.service.subsequences.create_service import SubsequencesCreate
from src.module.dataaccess.service.subsequences.read_service import SubsequencesRead

"""
    Tools Modules
"""
from restutil.result import ResData


class SubsequencesApplication(BaseService):
    """
        Application layer for Subsequences.
        Orchestrates mapping, business logic and persistence in MongoDB.
    """

    @deco.try_log
    def __init__(self):
        """
            Constructor
        """
        BaseService.__init__(self)

    @deco.try_log
    async def get(self, **kwargs) -> ResData:
        """
            Public method that receives params from the router controller to retrieve registers.
            If not provide arguments, It will be launch and search all.
            :return: result: ResultData object that includes the content and result operations
        """

        params = kwargs.get('kwargs', {})
        if not params:
            result: ResData = await SubsequencesRead().read()
        else:
            result: ResData = await SubsequencesRead().read_by_filters(params)

        return result

    @deco.try_log
    async def post(self, **kwargs) -> ResData:
        """
        Application Layer Method — Handles the subsequence generation use case.

        It coordinates the flow between the domain logic, mapper, and infrastructure
        layers, ensuring that each layer performs its specific responsibility:

        Args:
            **kwargs (dict): Dictionary containing the input parameters, expected to include
                             a key "kwargs"

        Returns:
            ResData: result of the persistence operation, including inserted document ID.
        """

        logic_result = await SubsequencesLogic().generate(kwargs["kwargs"]["products"])
        if logic_result.has_errors:
            return logic_result

        mapper_result = await SubsequencesMapper().dict_to_entity(logic_result.content)
        if logic_result.has_errors:
            return logic_result

        entity = mapper_result.content
        mongo_result = await SubsequencesCreate().insert(entity)

        return mongo_result
