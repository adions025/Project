#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Api modules
"""
from src.globals import deco, config_dict

"""
    Tools Modules
"""
from pymongo import MongoClient
from pymongo.collection import Collection
from typing import Optional, Any
from restutil.operations import ResOperationType as resType
from restutil.result import ResData


class BaseService:
    """
        BaseService for MongoDB.
        Handles connection, database access, and basic operations.
    """
    client: Optional[MongoClient] = None
    db: Optional[Any] = None

    @deco.try_log
    def __init__(self) -> None:
        """
        Constructor. Initializes MongoDB connection.
        In Mongo, same connection for read/write.
        """
        host = config_dict.DataBase.Mongo.ServerHost.get()
        port = config_dict.DataBase.Mongo.ServerPort.get()
        user = config_dict.DataBase.Mongo.UserName.get()
        password = config_dict.DataBase.Mongo.Password.get()
        database = config_dict.DataBase.Mongo.Database.get()

        uri = f"mongodb://{user}:{password}@{host}:{port}/" if user and password else f"mongodb://{host}:{port}/"

        self.client = MongoClient(uri)
        self.db = self.client[database]

    @deco.try_log
    def get_collection(self, collection_name: str) -> Collection:
        """
        Get a MongoDB collection.
        """
        return self.db[collection_name]

    @deco.try_log
    def insert_one(self, collection_name: str, document: dict) -> ResData:
        """
        Insert a single document into a collection.
        Returns the inserted document ID.
        """
        result: ResData = ResData()
        collection = self.get_collection(collection_name)
        insert_result = collection.insert_one(document)
        result.content = {"id": str(insert_result.inserted_id)}
        result.add_result(message="Document created!", res_type=resType.SUCCESS)
        return result

    @deco.try_log
    def find(self, collection_name: str, filters: Optional[dict] = None, projection: Optional[dict] = None) -> ResData:
        """
        Executes a MongoDB find query and returns results wrapped.

        Args:
            collection_name (str): Name of the MongoDB collection.
            filters (dict, optional): Query filters.
            projection (dict, optional): Fields to include/exclude.

        Returns:
            ResData: Wrapper containing the query result.
        """
        result = ResData()

        collection = self.get_collection(collection_name)
        cursor = collection.find(filters or {}, projection)
        documents = list(cursor)

        if not documents:
            result.add_result(message="No documents found", res_type=resType.WARNING)
        else:
            result.add_result(message="Documents retrieved successfully", res_type=resType.SUCCESS)

        result.content = documents
        return result
