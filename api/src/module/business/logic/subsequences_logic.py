#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from datetime import datetime
from itertools import combinations

"""
    Api modules
"""
from src.globals import deco

"""
    Tools Modules
"""
from restutil.result import ResData
from restutil.result import ResOperationType as resType


class SubsequencesLogic(object):
    """
    Domain Layer - Business Logic for subsequence generation.

    This class belongs to the Domain layer and encapsulates the core
    business.
    """

    def __init__(self) -> None:
        """
            Class constructor
        """
        pass

    @deco.try_log
    async def generate(self, sequence: list[int]) -> ResData:
        """
        Generate all possible subsequences from a given sequence.

        Args:
            sequence (list[int]): Original list of product ids.

        Returns:
            ResData: Object containing either:
                - content: dict with 'subSequences' and 'createdDate'.
                - or error message if sequence is empty.
        """
        result = ResData()
        if not sequence:
            result.add_result(message="Sequence cant be empty", res_type=resType.ERROR)
            return result

        subs = [list(c) for k in range(1, len(sequence) + 1) for c in combinations(sequence, k)]
        result.content = {"subSequences": subs, "createdDate": datetime.utcnow()}

        return result
