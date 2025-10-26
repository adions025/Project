#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
from pydantic import BaseModel, Field
from typing import List, Optional


class SequenceIn(BaseModel):
    products: List[int] = Field(..., description="Ids of products")

    class Config:
        model_config = dict(from_attributes=True)


class SubsequencesRead(BaseModel):
    id: Optional[str] = Field(default=None, description="MongoDB ObjectId")

    class Config:
        model_config = dict(from_attributes=True)
