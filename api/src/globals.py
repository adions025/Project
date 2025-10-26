#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
import json
import os
import yaml
from cryptography.fernet import Fernet
from fastapi import FastAPI
from restutil.decorators import Decorest
from restutil.dictionary import DictReader
from fastapi import status
from src.module.business.schemas.response.response_result import ResponseResult

# settings
if os.environ.get('SEK'):
    f = Fernet(os.environ.get('SEK'))
    sec_path = '%s/%s/%s' % (os.path.dirname(__file__), 'configuration', 'configuration.sec')
    with open(sec_path, "rb") as file:
        sec_data = file.read()
        decrypted_file = f.decrypt(sec_data)
        config_file = json.loads(decrypted_file.decode("utf-8"))
else:
    path = '%s/%s/%s' % (os.path.dirname(__file__), 'configuration', 'configuration.json')
    with open(path, encoding='utf-8') as json_file:
        config_file = json.load(json_file)
config_dict = DictReader(config_file=config_file)

path_settings = '%s/%s/%s' % (os.path.dirname(__file__), 'configuration', 'settings.yaml')
with open(path_settings, encoding='utf-8') as file:
    response_file = yaml.load(file, Loader=yaml.FullLoader)
settings = DictReader(config_file=response_file)

# application
app: FastAPI = FastAPI(title=config_dict.API_Name.get(), description=config_dict.API_Description.get())

# decorador try and catch
deco = Decorest()

# base responses
default_responses = {status.HTTP_200_OK: {"model": ResponseResult},
                     status.HTTP_400_BAD_REQUEST: {"model": ResponseResult},
                     status.HTTP_404_NOT_FOUND: {"model": ResponseResult}}
