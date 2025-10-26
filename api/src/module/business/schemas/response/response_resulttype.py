#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from pydantic import BaseModel, Field


class ResponseResultType(BaseModel):
    """
        Response Result Type Model
    """
    name: str = Field(title="Type Name Result")
    value: int = Field(title="Type Name number")
