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
from src.module.dataaccess.service.subsequences.read_service import SubsequencesRead as service_read
from src.module.dataaccess.service.subsequences.create_service import SubsequencesCreate as service_create
from test.module.dataaccess.subsequences.stub.stub_subsequences_create import StubSubsequencesCreate


class TestDataAccessSubsequencesRead(IsolatedAsyncioTestCase):
    """
    DataAccess Read Test Class
    """

    def setUp(self):
        """
        Method for set up Test
        """
        print('### Setup mocking service ###')
        self._service = service_read()
        self._service_create = service_create()
        self._message_has_errors = 'has_errors should be false'
        self._message_has_errors_true = 'has_errors should be True'

    async def test_read_all_subsequences_ok(self):
        """
        Test case read method
        """
        try:
            # Arrange
            model = StubSubsequencesCreate().stub_create_subsequences()
            await self._service_create.insert(entity=model)
            # Act
            actual_result = await self._service.read()
            # Assert
            self.assertEqual(actual_result.has_errors, False, self._message_has_errors)
        except Exception as ex:
            self.assertIsNone(ex)

    async def test_read_subsequences_ko(self):
        """
        Test case read method
        """
        try:
            # Arrange
            actual_result = await self._service.read_by_filters(filters=None)
            # Assert
            self.assertEqual(actual_result.has_errors, True, self._message_has_errors)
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
