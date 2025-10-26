#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

from fastapi.testclient import TestClient


def get_auth_headers(client: TestClient) -> dict:
    """
    Helper to obtain valid JWT authentication headers for testing.
    """
    token_response = client.post("/auth/token")
    assert token_response.status_code == 200, "Token endpoint failed"

    token_data = token_response.json()
    access_token = token_data["content"]["access_token"]

    return {"Authorization": f"Bearer {access_token}"}
