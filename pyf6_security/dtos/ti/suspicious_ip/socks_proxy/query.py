# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

suspicious_ip/socks_proxy: query parameters DTO.
"""
from typing import Optional
from datetime import datetime
from dataclasses import dataclass

from ....mixins import Query_Mixin
from ....descriptors import Bounded_Int


# limit=5000&seqUpdate=0&df=2026-10-10&dt=2026-10-10

@dataclass
class Suspicious_Ip_Socks_Proxy_Q_DTO( Query_Mixin ):
    limit: int = Bounded_Int( default=5000, gt=0, le=5000 )
    seqUpdate: int = Bounded_Int( default=0, ge=0 )
    df: Optional[ datetime ] = None
    dt: Optional[ datetime ] = None
    q: Optional[ str ] = None
