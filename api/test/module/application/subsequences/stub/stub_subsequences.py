#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'


class StubSubsequences:
    """
    Class for Stubs of Entity Subsequence
    """

    def stub_subsequences_create_ok(self):
        """
        Stub to Create Subsequences OK
        """
        return {
            "products": [12, 13, 14, 15, 16]
        }

    def stub_subsequences_create_to_ok(self):
        """
        Stub to Create Subsequences OK
        """
        return {
            "products": [20]
        }

    def stub_subsequences_create_ko(self):
        """
        Stub to Create Entity Subsequences KO
        """
        return {
            "products": "1"
        }
