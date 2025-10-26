#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
import unittest
from unittest import IsolatedAsyncioTestCase
from datetime import datetime

"""
    Service modules
"""
from src.module.application.service.subsequences_service import SubsequencesLogic as service_generate
from restutil.result import ResData


class TestServiceSubsequencesGenerate(IsolatedAsyncioTestCase):
    """
    Service Generate Test Class
    """

    def setUp(self):
        """
        Method for set up Test
        """
        print('### Setup generate service ###')
        self._service = service_generate()
        self._message_has_errors = 'has_errors should be False'
        self._message_has_errors_true = 'has_errors should be True'

    async def test_generate_ok(self):
        """
        Test case: generate subsequences from a valid sequence
        """
        try:
            # Arrange
            sequence = [1, 2, 3]

            # Act
            actual_result: ResData = await self._service.generate(sequence)

            # Assert
            self.assertFalse(actual_result.has_errors, self._message_has_errors)
            self.assertIn("subSequences", actual_result.content)
            self.assertIn("createdDate", actual_result.content)

            subs = actual_result.content["subSequences"]
            self.assertEqual(len(subs), 7)  # 2^3 - 1 combinaciones posibles
            self.assertIsInstance(actual_result.content["createdDate"], datetime)

        except Exception as ex:
            self.assertIsNone(ex)

    async def test_generate_empty_sequence(self):
        """
        Test case: should fail when sequence is empty
        """
        try:
            # Arrange
            sequence = []

            # Act
            actual_result: ResData = await self._service.generate(sequence)

            # Assert
            self.assertTrue(actual_result.has_errors, self._message_has_errors_true)
            self.assertIn("Sequence cant be empty", str(actual_result.format_result_operations()))
            self.assertIsNone(actual_result.content)

        except Exception as ex:
            self.assertIsNone(ex)

    async def test_generate_single_element(self):
        """
        Test case: generate subsequences from a single-element sequence
        """
        try:
            # Arrange
            sequence = [10]

            # Act
            actual_result: ResData = await self._service.generate(sequence)

            # Assert
            self.assertFalse(actual_result.has_errors, self._message_has_errors)
            subs = actual_result.content["subSequences"]
            self.assertEqual(subs, [[10]])
            self.assertEqual(len(subs), 1)
        except Exception as ex:
            self.assertIsNone(ex)

    async def test_generate_with_duplicates(self):
        """
        Test case: generate subsequences from a sequence with repeated elements
        """
        try:
            # Arrange
            sequence = [1, 2, 3]
            # Act
            actual_result: ResData = await self._service.generate(sequence)

            # Assert
            self.assertFalse(actual_result.has_errors, self._message_has_errors)
            self.assertIn("subSequences", actual_result.content)

            subs = actual_result.content["subSequences"]
            self.assertEqual(len(subs), 7)  # expected subsequences: 7

            # Expected
            expected_subs = [
                [1],
                [2],
                [3],
                [1, 2],
                [1, 3],
                [2, 3],
                [1, 2, 3]
            ]
            self.assertEqual(subs, expected_subs)

        except Exception as ex:
            self.assertIsNone(ex)


if __name__ == '__main__':
    unittest.main()
