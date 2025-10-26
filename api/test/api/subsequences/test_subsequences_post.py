#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
import json
import unittest
from unittest import TestCase

"""
    Api modules
"""
from test.api.subsequences.stub.stub_subsequences import StubSubsequences
from test.api.helpers.auth_helper import get_auth_headers
from main import init_app

"""
    Tools Modules
"""
from fastapi.testclient import TestClient

app = init_app()


class TestSubsequencesPost(TestCase):
    """
    Integration test
    Class for test endpoint Subsequences
    """

    def setUp(self):
        """
        Method for set up Test
        """
        self.client = TestClient(app)
        self.headers = get_auth_headers(self.client)

    def test_subsequences_post_ok_200(self):
        """
        Test if endpoint subsequences return http code 200.
        """
        try:
            # Arrange
            payload = StubSubsequences().stub_subsequence_create_ok()
            response = self.client.post('subsequences', json=payload, headers=self.headers)
            # Assert
            if response.status_code == 200:
                response_json = json.loads(response.content.decode('utf-8'))
                self.assertEqual(response.status_code, 200, 'Should be 200')
                self.assertEqual(response_json['has_errors'], False, 'Should be False')
            else:
                self.assertEqual(response.status_code, 200, 'Status code should be 200')
        except Exception as ex:
            self.assertIsNone(ex)

    def test_subsequences_post_ko_400(self):
        """
        Test if endpoint subsequences return http code 400.
        """
        try:
            # Arrange repeated key
            payload = StubSubsequences().stub_subsequences_create_ko()
            response = self.client.post('subsequences', json=payload, headers=self.headers)
            # Assert
            if response.status_code == 400:
                self.assertEqual(response.status_code, 400, 'Should be 400')
            else:
                self.assertEqual(response.status_code, 400, 'Status code should be 400')
        except Exception as ex:
            self.assertIsNone(ex)

    def test_subsequences_post_ko_404(self):
        """
        Test if endpoint subsequences return http code 404.
        """
        try:
            # Arrange
            response = self.client.post('/subsequences/a', json=StubSubsequences().stub_subsequences_create_ko())
            # Assert
            if response.status_code == 404:
                self.assertEqual(response.status_code, 404, 'Should be 404')
            else:
                self.assertEqual(response.status_code, 404, 'Status code should be 404')
        except Exception as ex:
            self.assertIsNone(ex)

    def tearDown(self):
        """
        Method for finished test
        """


if __name__ == '__main__':
    unittest.main()
