#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from typing import Any
from pydantic import BaseModel, Field

"""
    Api Modules
"""
from src.module.business.schemas.response.response_resulttype import ResponseResultType


class ResponseResultOperation(BaseModel):
    """
        Response Result Operation Entity
    """
    message: Any = Field(title="Response message")
    result_type: ResponseResultType = Field(title="Result type response data schemas")
