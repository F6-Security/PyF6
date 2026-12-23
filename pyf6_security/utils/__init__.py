# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

Library utilities.

    helpers        ->  Validator, ParserHelper, ProxyConfigurator  (former pyf6/utils.py)
    adapter        ->  TIAdapter, DRPAdapter, TIPlaybookAdapter, DRPPlaybookAdapter  (former pyf6_utils)
    adapter_utils  ->  ConfigParser, FileHandler, hash constants  (former pyf6_utils)
    decorators     ->  cache_data, pid_handler  (former pyf6_utils)

The package re-exports the names of the former pyf6/utils.py, so `from pyf6_security.utils import ParserHelper`
works as before. The former pyf6_utils modules are not imported here: adapter needs pollers,
which import this package. Import them by module:

    from pyf6_security.utils.adapter import TIAdapter
    from pyf6_security.utils.adapter_utils import FileHandler
    from pyf6_security.utils.decorators import cache_data
"""
from datetime import datetime
from typing import Union, Dict, Any
from urllib.parse import urljoin

from ..const import CollectionConsts
from ..exception import InputException, EmptyCredsError, BadProtocolError, EncryptionError
from .helpers import Validator, ParserHelper, ProxyConfigurator

try:
    import yaml
except Exception:
    pass


__all__ = [
    "Validator",
    "ParserHelper",
    "ProxyConfigurator",
    # legacy: the former pyf6/utils.py had no __all__, so "import *" also exported its imports
    "CollectionConsts",
    "InputException",
    "EmptyCredsError",
    "BadProtocolError",
    "EncryptionError",
    "datetime",
    "urljoin",
    "Union",
    "Dict",
    "Any",
]
if "yaml" in globals():
    __all__.append("yaml")
