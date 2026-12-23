# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

Backward compatible entry point: the code lives in the models, generators and pollers packages.

The module keeps every name of the pre-split pyf6.py, so `from pyf6_security.pyf6 import X`
and `from pyf6_security.pyf6 import *` work as before.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import logging
from urllib.parse import urljoin, urlencode
from typing import Union, Optional, List, Dict, Any, Generator, Tuple

import requests
from requests import Response
from requests.auth import HTTPBasicAuth
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .const import TechnicalConsts, RequestConsts, CollectionConsts
from .exception import (
    ConnectionException,
    InputException,
    ParserException,
    FileTypeError,
    EmptyCredsError,
    EmptyDataError,
    MissingKeyError,
    BadProtocolError,
    EncryptionError,
)
from .generators import (
    FeedGenerator,
    Parser,
    TIUpdateFeedGenerator,
    TISearchFeedGenerator,
    DPRUpdateFeedGenerator,
    ASMUpdateFeedGenerator,
)
from .models import GeneratorInfo, TIGeneratorInfo, DRPGeneratorInfo, ASMGeneratorInfo
from .pollers import Poller, TIPoller, DRPPoller, ASMPoller
from .utils import Validator, ParserHelper

try:
    from typing import Literal
except ImportError:
    # python < 3.8
    pass


logger = logging.getLogger(TechnicalConsts.logger_name)

__all__ = [
    # library
    "GeneratorInfo",
    "TIGeneratorInfo",
    "DRPGeneratorInfo",
    "ASMGeneratorInfo",
    "FeedGenerator",
    "Parser",
    "TIUpdateFeedGenerator",
    "TISearchFeedGenerator",
    "DPRUpdateFeedGenerator",
    "ASMUpdateFeedGenerator",
    "Poller",
    "TIPoller",
    "DRPPoller",
    "ASMPoller",
    "Validator",
    "ParserHelper",
    "TechnicalConsts",
    "RequestConsts",
    "CollectionConsts",
    "ConnectionException",
    "InputException",
    "ParserException",
    "FileTypeError",
    "EmptyCredsError",
    "EmptyDataError",
    "MissingKeyError",
    "BadProtocolError",
    "EncryptionError",
    "logger",
    # legacy: the pre-split module had no __all__, so "import *" also exported its imports
    "dataclass",
    "datetime",
    "timezone",
    "json",
    "logging",
    "urljoin",
    "urlencode",
    "Union",
    "Optional",
    "List",
    "Dict",
    "Any",
    "Generator",
    "Tuple",
    "requests",
    "Response",
    "HTTPBasicAuth",
    "HTTPAdapter",
    "Retry",
]
if "Literal" in globals():
    __all__.append("Literal")
