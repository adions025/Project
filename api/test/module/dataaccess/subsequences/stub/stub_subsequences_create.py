#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from datetime import datetime

"""
    Api modules
"""
from src.module.dataaccess.entity.subsequences import Subsequences


class StubSubsequencesCreate:
    """
        Request stub for Subsequences.
    Args:
        object ([type]): Class type.
    """

    def __init__(self):
        """
        Stub class constructor
        """
        self._date_pattern_long = '%Y-%m-%dT%H:%M:%S.%fZ'

    def stub_create_subsequences(self) -> Subsequences:
        """
            Stub with Subsequences entity
        Returns:
            Subsequences: Entity Subsequences
        """
        result = Subsequences(
            subSequences='[[100]]',
            createdDate=datetime.utcnow()
        )
        return result

    def stub_create_subsequences_test(self) -> Subsequences:
        """
            Stub with Subsequences entity
        Returns:
            Subsequences: Entity Subsequences
        """
        result = Subsequences(
            subSequences='[[200]]',
            createdDate=datetime.utcnow()
        )
        return result

    def stub_create_subsequences_without_one_required(self) -> Subsequences:
        """
            Stub with Subsequences entity (without one required)
        Returns:
            Subsequences: Entity Subsequences
        """
        result = Subsequences(
            subSequences='[[1], [10], [20]]'
        )
        return result
