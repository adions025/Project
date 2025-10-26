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
from src.module.dataaccess.service.subsequences.create_service import SubsequencesCreate as create_service
from test.module.dataaccess.subsequences.stub.stub_subsequences_create import StubSubsequencesCreate


class TestDataAccessSubsequencesCreateIT(IsolatedAsyncioTestCase):
    """
    DataAccess Create Test Class
    """

    def setUp(self):
        """
        Method for set up Test
        """
        print('### Setup mocking service ###')
        self._service = create_service()
        self._message_has_errors = 'has_errors should be false'
        self._message_has_errors_true = 'has_errors should be True'

    async def test_create_subsequences_ok(self):
        """
        Test case create method
        """
        try:
            # Arrange
            model = StubSubsequencesCreate().stub_create_subsequences_test()
            actual_result = await self._service.insert(entity=model)
            # Assert
            self.assertEqual(actual_result.has_errors, False, self._message_has_errors)
        except Exception as ex:
            self.assertIsNone(ex)

    async def test_create_subsequences_ko(self):
        """
        Test case create method
        """
        try:
            # Arrange
            model = StubSubsequencesCreate().stub_create_subsequences_without_one_required()
            actual_result = await self._service.insert(entity=model)
            # Assert
            self.assertEqual(actual_result.has_errors, True, self._message_has_errors_true)
        except Exception as ex:
            self.assertIsNone(ex)

    def tearDown(self):
        """
        Method for finished test
        """
        print('### Close Session ###')
        self._service.client.close()


if __name__ == '__main__':
    unittest.main()
