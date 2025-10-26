#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

import argparse
import os

from cryptography.fernet import Fernet


class Cryto(object):
    """[summary]
    This class provide methods for do encryption of sensible data
    Args:
        object ([type]): [description]
    """

    def __init__(self) -> None:
        """[summary]
        Class constructor
        """
        pass

    def encript_file(self, key: str) -> None:
        """[summary]
        Request key and using fernet, encrypt file. For decrypt file, it's necessary provide key
        Args:
            key ([type]): encrypt key
        """
        try:
            f = Fernet(key)
            path = '%s/%s/%s/%s' % (
                os.path.dirname(os.path.abspath(__file__)), 'src', 'configuration', 'configuration.json')
            path_enc = '%s/%s/%s/%s' % (
                os.path.dirname(os.path.abspath(__file__)), 'src', 'configuration', 'configuration.sec')
            with open(path, 'rb') as file_insecure:
                file_info = file_insecure.read()
            file_encrypted = f.encrypt(file_info)
            with open(path_enc, 'wb') as file_secure:
                file_secure.write(file_encrypted)
        except Exception as ex:
            print(ex)

    def get_key(self) -> None:
        """[summary]
        Method used for get a new encrypt key.
        Returns:
            str: [description]
        """
        try:
            key = Fernet.generate_key()
            print('Key: %s' % key.decode("utf-8"))
        except Exception as ex:
            print(ex)


parser = argparse.ArgumentParser(description='Crypto')
parser.add_argument('-k', '--key', help='Encrypt key', required=False)
parser.add_argument('-gk', '--gkey', help='Create a new key', required=False, action='store_true')
parser = parser.parse_args()

if __name__ == '__main__':
    try:
        if parser.key:
            Cryto().encript_file(parser.key)
        elif parser.gkey:
            Cryto().get_key()
        else:
            print('You need to provide params. Please write crp.py -h or python3 crp.py -h for help!.')
    except KeyboardInterrupt:
        exit()
