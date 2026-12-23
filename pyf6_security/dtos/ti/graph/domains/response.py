# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

graph/domains: response DTOs.
"""
from typing import List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Graph_Domains_Item_DTO( Response_Mixin ):
    domain: str
    matched_field: str
    # "current" or "history"
    matched_source: str
    # when the domain appeared / was updated in the F6 database, not the registration date
    created_at: Optional[ datetime ] = None
    updated_at: Optional[ datetime ] = None
    # present only when matched_source == "history"
    first_seen: Optional[ datetime ] = None
    last_seen: Optional[ datetime ] = None


@dataclass
class Graph_Domains_R_DTO( Response_Mixin ):
    # total number of found domains, not the page size
    count: int
    items: List[ Graph_Domains_Item_DTO ] = field( default_factory=list )
