#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global Modules
"""
from src.globals import app

"""
    Tools
"""
from restutil.fastapi.openapi import custom_openapi
from fastapi.openapi.utils import get_openapi
from fastapi import APIRouter
import uvicorn

"""
    Api modules
"""
from src.api import isalive_route
from src.api import auth_route
from src.api import subsequences_route


def init_app():
    router = APIRouter()
    router.include_router(isalive_route.router, prefix="/isalive", tags=["isalive"])
    router.include_router(auth_route.router, prefix="/auth", tags=["auth"])
    router.include_router(subsequences_route.router, prefix="/subsequences", tags=["subsequences"])

    app.include_router(router)
    openapi = get_openapi(title=app.title, description=app.description, version=app.version, routes=app.routes)
    app.openapi = custom_openapi(openapi)
    return app


if __name__ == '__main__':
    uvicorn.run("main:init_app", host='0.0.0.0', reload=False)
