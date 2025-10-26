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


class TestApplicationSubsequencesGetServiceIT(IsolatedAsyncioTestCase):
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

    async def test_application_subsequences_get_all_results_ok(self) -> None:
        """
        Test case get_all method with results
        """
        try:
            await SubsequencesApplication().post(kwargs=StubSubsequences().stub_subsequences_create_to_ok())
            # Assert
            result = await SubsequencesApplication().get(kwargs={})
            self.assertEqual(result.has_errors, False, self._message_has_errors)
        except Exception as ex:
            self.assertIsNone(ex)

    async def test_application_subsequences_get_all_ok(self) -> None:
        """
        Test case get_all method
        """
        try:
            # Arrange
            actual_result = await SubsequencesApplication().get(kwargs={})
            # Assert
            self.assertEqual(actual_result.has_errors, False, self._message_has_errors)
        except Exception as ex:
            self.assertIsNone(ex)

    async def test_application_subsequences_get_ko(self) -> None:
        """
        Test case get method ko
        """
        try:
            # Arrange
            actual_result = await SubsequencesApplication().get(kwargs={"id": "justtest"})
            # Assert
            self.assertEqual(actual_result.has_errors, True, self._message_has_errors_true)
        except Exception as ex:
            self.assertIsNone(ex)

    async def test_application_subsequences_get_string_id_ko(self) -> None:
        """
        Test case get method found by string id, them, result returned all data.
        """
        try:
            # Arrange
            actual_result = await SubsequencesApplication().get(kwargs={'id': 'abc'})
            # Assert
            self.assertEqual(actual_result.has_errors, True, self._message_has_errors_true)
        except Exception as ex:
            self.assertIsNone(ex)

    def tearDown(self) -> None:
        """
        Method for finished test
        """


if __name__ == '__main__':
    unittest.main()
