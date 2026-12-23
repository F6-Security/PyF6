# -*- encoding: utf-8 -*-
"""
Copyright (c) 2023 - present by F6
"""
import os
import json
import re
import logging
from datetime import datetime
from enum import Enum
from typing import Union, List, Dict, Any
from urllib.parse import urljoin

try:
    import yaml
except Exception:
    pass

from ..exception import InputException, EmptyCredsError, BadProtocolError, EncryptionError
from .helpers import Validator as BaseValidator
from .helpers import ProxyConfigurator as BaseProxyConfigurator


class Validator(BaseValidator):

    @classmethod
    def validate_collections(cls, config):
        ## type: (dict) -> Literal[True]
        __collections = config.get("collections", None)

        if not __collections:
            raise KeyError("A key 'collections' was not found in YAML file")

        for collection in __collections.keys():
            try:
                # __collections[collection]["default_date"] or
                __collections[collection]["enable"]
            except KeyError as err:
                raise KeyError("A key {} was not found in 'collection' dict".format(err))

        return True

    @classmethod
    def validate_keys(cls, config):
        ## type: (dict) -> Literal[True]
        __collections = config.keys()

        for collection in __collections:
            if not config[collection]:
                raise KeyError("Keys was not found in collection {}".format(collection))

            for key in config[collection]:
                if not config[collection][key]:
                    raise ValueError("A key '{}' value is empty.".format(key))

        return True


class ConfigParser:

    def get_creds(self, config, key=None):
        # type: (dict, Union[int, str]) -> __get_enum_creds
        """Collect credentials from **YAML config**, filtered by **key**"""

        if key:
            __creds = config.get(key, None)
        else:
            __creds = config

        if __creds:
            return self.__get_enum_creds(**__creds)
        raise EmptyCredsError("Credentials not found")

    @staticmethod
    def __get_enum_creds(**kwargs):
        """
        Receive any kwargs to return Enum class with them.

        class Creds(Enum):
            API_KEY = kwargs.get("api_key", None)
            API_URL = kwargs.get("api_url", None)

            USERNAME = kwargs.get("username", None)
            PASSWORD = kwargs.get("password", None)

            IP = kwargs.get("ip", None)
            PORT = kwargs.get("port", None)

            BIG_DATA_LIMIT = kwargs.get("big_data_limit", None)
            DEFULT_LIMIT = kwargs.get("default_limit", None)

            DATA_DIR = kwargs.get("data_dir", None)
        """
        return Enum(
            'Creds',
            list(zip(
                # make each key uppercase by 'map' function, which apply 'upper' method to keys
                list(map(lambda x: x.upper(), kwargs.keys())),
                kwargs.values()
            )),
            module=__name__
        )

    @staticmethod
    def get_collection_default_date(config, collection):
        # type: (dict, str) -> str
        """Check **YAML config** by **collection** key and gather *default_date* field as str"""
        return str(config["collections"][collection]["default_date"])

    @staticmethod
    def get_collection_seq_update(config, collection):
        # type: (dict, dict) -> int
        """Check **YAML config** by **collection** key and gather *seqUpdate* field as int"""
        return int(config["collections"][collection]["default_date"])

    @staticmethod
    def get_enabled_collections(config):
        # type: (dict) -> List[str]
        """Check **YAML config** by *collection* key and gather enabled endpoints in list"""
        __collections = list()
        for collection in config["collections"].keys():
            if config["collections"][collection]["enable"]:
                __collections.append(collection)
        return __collections

    @staticmethod
    def get_disabled_collections(config):
        # type: (dict) -> List[str]
        """Check **YAML config** by *collection* key and gather enabled endpoints in list"""
        __collections = list()
        for collection in config["collections"].keys():
            if not config["collections"][collection]["enable"]:
                __collections.append(collection)
        return __collections


class FileHandler:
    """Singleton decorator for borg state logic"""
    # singleton state sharing
    _shared_borg_state = {}

    def __new__(cls, *args, **kwargs):
        obj = super(FileHandler, cls).__new__(cls, *args, **kwargs)
        obj.__dict__ = cls._shared_borg_state
        return obj

    def __init__(self):
        # self._magic = Magic(mime=True)  # For MIME types
        pass

    @staticmethod
    def is_exist(file):
        # type: (str) -> bool
        """Check if the **file** is existed"""
        return os.path.exists(file)

    @staticmethod
    def is_empty(file):
        # type: (str) -> bool
        """Check if the **file** is empty"""
        return True if os.stat(file).st_size == 0 else False

    # def is_yaml(self, file):
    #     # type: (str) -> bool
    #     """Check if the **file** is YAML"""
    #     return self.mime_type(file) == "text/plain" and \
    #            file.split(".")[-1] == "yaml" or \
    #            file.split(".")[-1] == "yml"

    # def is_json(self, file):
    #     # type: (str) -> bool
    #     """Check if the **file** is JSON"""
    #     return self.mime_type(file) == "application/json"

    # def mime_type(self, file):
    #     # type: (str) -> str
    #     """Return the **file** mime type"""
    #     return self._magic.from_file(file)

    def save_collection_info(self, config, collection, source="Adapter", **kwargs):
        # type: (str, Union[str, List], str, Dict) -> None
        """
        Update collection metadata at YAML config.

        :param config: path to the config
        :param collection: list of collections or single name
        :param source: **Adapter** for enabled collections only, else for all
        :param kwargs: args like {"seqUpdate": seq_update, "default_date": date}
        """

        if not self.is_exist(config):
            raise FileExistsError("File not exist!")

        # singleton logic
        in_progress = self._shared_borg_state.get("in_progress", False)
        if in_progress:
            while self._shared_borg_state.get("in_progress", False):
                pass
            self._in_progress = True

        # save data logic
        with open(config, "r") as f:
            data = yaml.safe_load(f)

        if isinstance(collection, list):
            for col in collection:
                if source == "Adapter":
                    if data["collections"][col]["enable"]:
                        for k, v in kwargs[col].items():
                            data["collections"][col][k] = v
                else:
                    for k, v in kwargs[col].items():
                        data["collections"][col][k] = v
        else:
            if source == "Adapter":
                if data["collections"][collection]["enable"]:
                    for k, v in kwargs.items():
                        data["collections"][collection][k] = v
            else:
                for k, v in kwargs.items():
                    data["collections"][collection][k] = v

        with open(config, "w") as f:
            yaml.dump(data, f, default_flow_style=False, sort_keys=True)

        # change status for next instance
        self._in_progress = False

    def read_yaml_config(self, config):
        # type: (str) -> Dict[str, dict]
        """Read **YAML config** data"""
        if not self.is_exist(config):
            raise FileExistsError("File not exist!")
        # if not self.is_yaml(config):
        #     raise FileTypeError("File type not supported! Expected YML file!")

        # singleton logic
        in_progress = self._shared_borg_state.get("in_progress", False)
        if in_progress:
            while self._shared_borg_state.get("in_progress", False):
                pass
            self._in_progress = True

        with open(config, "r") as f:
            _config = yaml.safe_load(f)

        # change status for next instance
        self._in_progress = False

        return _config

    def read_json_config(self, config):
        # type: (str) -> Dict[str, dict]
        """Read **JSON config** data"""
        if not self.is_exist(config):
            raise FileExistsError("File not exist!")
        # if not self.is_json(config):
        #     raise FileTypeError("File type not supported! Expected JSON file!")

        # singleton logic
        in_progress = self._shared_borg_state.get("in_progress", False)
        if in_progress:
            while self._shared_borg_state.get("in_progress", False):
                pass
            self._in_progress = True

        with open(config, "r") as f:
            _config = json.load(f)

        # change status for next instance
        self._in_progress = False

        return _config

    def save_data_to_yaml_config(self, data, config):
        # type: (Any, str) -> None
        """Save **YAML config** data"""
        if not self.is_exist(config):
            raise FileExistsError("File not exist!")
        # if not self.is_yaml(config):
        #     raise FileTypeError("File type not supported! Expected YML file!")

        # singleton logic
        in_progress = self._shared_borg_state.get("in_progress", False)
        if in_progress:
            while self._shared_borg_state.get("in_progress", False):
                pass
            self._in_progress = True

        with open(config, "w") as f:
            yaml.dump(data, f, default_flow_style=False, sort_keys=True)

        # change status for next instance
        self._in_progress = False

    def save_data_to_json_config(self, data, config):
        # type: (Any, str) -> None
        """Save **JSON config** data"""
        if not self.is_exist(config):
            raise FileExistsError("File not exist!")
        # if not self.is_json(config):
        #     raise FileTypeError("File type not supported! Expected JSON file!")

        # singleton logic
        in_progress = self._shared_borg_state.get("in_progress", False)
        if in_progress:
            while self._shared_borg_state.get("in_progress", False):
                pass
            self._in_progress = True

        with open(config, "w") as f:
            json.dump(data, f, indent=4)

        # change status for next instance
        self._in_progress = False


class ProxyConfigurator(BaseProxyConfigurator):

    @staticmethod
    def check_proxy_connection():
        pass


_HASH_REGEX = {
    "MD5": (r"^[a-fA-F0-9]{32}$", "MD5"),
    "MD6": (r"^[a-fA-F0-9]{32}|[a-fA-F0-9]{40}|[a-fA-F0-9]{56}|[a-fA-F0-9]{64}|[a-fA-F0-9]{96}|[a-fA-F0-9]{128}$", "MD6"),
    "RIPEMD160": (r"^[a-fA-F0-9]{40}$", "RIPEMD-160"),
    "SHA1": (r"^[a-fA-F0-9]{40}$", "SHA-1"),
    "SHA224": (r"^[a-fA-F0-9]{56}$", "SHA-224"),
    "SHA256": (r"^[a-fA-F0-9]{64}$", "SHA-256"),
    "SHA384": (r"^[a-fA-F0-9]{96}$", "SHA-384"),
    "SHA512": (r"^[a-fA-F0-9]{128}$", "SHA-512"),
    "SHA3224": (r"^[a-fA-F0-9]{56}$", "SHA3-224"),
    "SHA3256": (r"^[a-fA-F0-9]{64}$", "SHA3-256"),
    "SHA3384": (r"^[a-fA-F0-9]{96}$", "SHA3-384"),
    "SHA3512": (r"^[a-fA-F0-9]{128}$", "SHA3-512"),
    "SSDEEP": (r"^[a-zA-Z0-9/+:.]{1,128}$", "SSDEEP"),
    "WHIRLPOOL": (r"^[a-fA-F0-9]{128}$", "WHIRLPOOL"),
    "TLSH": (r"^[a-fA-F0-9]{70}$", "TLSH"),
}


def escape_quotes_and_backslashes(s):
    return s.replace(u'\\', u'\\\\').replace(u"'", u"\\'")


def determine_hash_algorithm_by_length(file_hash):
    """Determine file hash algorithm from length"""
    if len(file_hash) == 64:
        return "SHA-256"
    elif len(file_hash) == 40:
        return "SHA-1"
    elif len(file_hash) == 32:
        return "MD5"
    msg = f"Could not determine hash type for {file_hash}. Only MD5, SHA1 and SHA256 hashes are supported"
    raise ValueError(msg)


class _Constant(object):
    pass


class StringConstant(_Constant):
    """Pattern string constant

    Args:
        value (str): string value
    """

    def __init__(self, value, from_parse_tree=False):
        self.needs_to_be_quoted = not from_parse_tree
        self.value = value

    def __str__(self):
        return "'%s'" % (escape_quotes_and_backslashes(self.value) if self.needs_to_be_quoted else self.value)


class HashConstant(StringConstant):
    """Pattern hash constant

    Args:
        value (str): hash value
        type (str): hash algorithm name. Supported hash algorithms:
            "MD5", "MD6", RIPEMD160", "SHA1", "SHA224", "SHA256",
            "SHA384", "SHA512", "SHA3224", "SHA3256", "SHA3384",
            "SHA3512", "SSDEEP", "WHIRLPOOL"
    """
    def __init__(self, value, type):
        key = type.upper().replace('-', '')
        if key in _HASH_REGEX:
            vocab_key = _HASH_REGEX[key][1]
            if not re.match(_HASH_REGEX[key][0], value):
                raise ValueError("'%s' is not a valid %s hash" % (value, vocab_key))
            super(HashConstant, self).__init__(value)

