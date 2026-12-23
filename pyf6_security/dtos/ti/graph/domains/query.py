# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

graph/domains: query parameters DTO.
"""
from typing import Optional
from dataclasses import dataclass

from ....mixins import Query_Mixin
from ....descriptors import Bounded_Int, One_Of
from .....exception import InputException


# GET /api/v2/utils/graph/domains - reverse WHOIS, see tools/graph_domains_api.md
# field=email&value=admin@google.com&scope=current&limit=10&offset=0

MAX_WINDOW = 10_000


@dataclass
class Graph_Domains_Q_DTO( Query_Mixin ):
    field: str = One_Of( "email", "name", "org", "address", "city", "country", "nic_handle", "customer_id", "nameservers" )
    # exact case-insensitive match against the whole attribute value
    value: str
    # "all" is a synonym for "history"
    scope: Optional[ str ] = One_Of( "current", "history", "all", default=None )
    limit: int = Bounded_Int( default=10, ge=1, le=20 )
    offset: int = Bounded_Int( default=0, ge=0 )

    def __post_init__( self ) -> None:
        if self.offset + self.limit > MAX_WINDOW:
            raise InputException( f"offset + limit must not exceed { MAX_WINDOW }" )
