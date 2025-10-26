#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
import unittest
from unittest import IsolatedAsyncioTestCase

"""
    Api modules
"""
from src.module.application.service.subsequences_service import SubsequencesApplication
from test.module.application.subsequences.stub.stub_subsequences import StubSubsequences

"""
    Tools Modules
"""


class TestApplicationSubsequencesPostServiceIT(IsolatedAsyncioTestCase):
    """
    Integration Test
    Class contains test cases for each method of application module.
    """

    def setUp(self) -> None:
        """
        Method for set up Test
        """
        self._message_has_errors = 'has_errors should be false'
        self._message_has_errors_true = 'has_errors should be True'

    async def test_application_subsequences_post_ok(self) -> None:
        """
        Test case post method
        """
        try:
            # Arrange
            result = await SubsequencesApplication().post(kwargs=StubSubsequences().stub_subsequences_create_ok())
            # Assert
            self.assertEqual(result.has_errors, False, self._message_has_errors)
        except Exception as ex:
            self.assertIsNone(ex)

    async def test_application_subsequences_post_ko(self) -> None:
        """
        Test case post method
        """
        try:
            # Arrange
            actual_result = await SubsequencesApplication().post(kwargs={})
            # Assert
            self.assertEqual(actual_result.has_errors, True, self._message_has_errors_true)
        except Exception as ex:
            self.assertIsNone(ex)

    def tearDown(self) -> None:
        """
        Method for finished test
        """


