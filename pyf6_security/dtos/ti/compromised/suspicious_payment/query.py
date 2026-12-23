# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/suspicious_payment: query parameters DTO.
"""
from typing import Optional
from datetime import datetime
from dataclasses import dataclass

from ....mixins import Query_Mixin
from ....descriptors import Bounded_Int


# limit=500&seqUpdate=0&df=2026-10-10&dt=2026-10-20

@dataclass
class Compromised_Suspicious_Payment_Q_DTO( Query_Mixin ):
    limit: int = Bounded_Int( default=500, gt=0, lt=1000 )
    seqUpdate: int = Bounded_Int( default=0, ge=0 )
    df: Optional[ datetime ] = None
    dt: Optional[ datetime ] = None
    q: Optional[ str ] = None
