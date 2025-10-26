#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from typing import Any, Sequence
from pydantic import BaseModel, Field

"""
    Api Modules
"""
from src.module.business.schemas.response.response_resultoperation import ResponseResultOperation


class ResponseResult(BaseModel):
    """
        Response Result Data Model
    """
    content: Any = Field(title="Object with the content of the response")
    has_errors: bool = Field(title="Display true or false if return contains errors")
    result: Sequence[ResponseResultOperation] = Field(title="Response result operation tuple")
