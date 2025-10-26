#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    DataAccess Entity
"""

from datetime import datetime
from typing import Optional

from bson import ObjectId
from pydantic import BaseModel, Field


class Subsequences(BaseModel):
    """
    Entity representing a subsequence document stored in MongoDB.

    Each document contains:
    - `_id`: MongoDB unique ObjectId.
    - `subSequences`: the generated list of subsequences (list of lists of integers).
    - `createdDate`: creation in the database.
    """
    id: Optional[str] = Field(default=None, alias="_id", description="Document identifier")
    subSequences: str = Field(..., description="Serialized string representing the generated subsequences")
    createdDate: Optional[datetime] = Field(default=None, description="Creation timestamp of the document")

    class Config:
        arbitrary_types_allowed = True
        populate_by_name = True
        json_encoders = {ObjectId: str, datetime: lambda v: v.isoformat() if v else None}
