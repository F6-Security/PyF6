# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/breached: query parameters DTO.
"""
from typing import Optional
from datetime import datetime
from dataclasses import dataclass

from ....mixins import Query_Mixin
from ....descriptors import Bounded_Int
from .....exception import InputException


# limit=100&seqUpdate=0&df=2026-10-10&dt=2026-10-20&apply_hunting_rules=1

@dataclass
class Compromised_Breached_Q_DTO( Query_Mixin ):
    limit: int = Bounded_Int( default=100, gt=0, lt=1000 )
    seqUpdate: int = Bounded_Int( default=0, ge=0 )
    # API requires df and dt together (400 otherwise) and rejects too long ranges
    df: Optional[ datetime ] = None
    dt: Optional[ datetime ] = None
    q: Optional[ str ] = None
    apply_hunting_rules: Optional[ int ] = Bounded_Int( default=None, ge=0, le=1 )

    def __post_init__( self ) -> None:
        if ( self.df is None ) != ( self.dt is None ):
            raise InputException( "df and dt must be passed together" )
