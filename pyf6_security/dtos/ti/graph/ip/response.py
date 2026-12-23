# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

graph/ip: response DTOs.
"""
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Graph_Ip_R_DTO( Response_Mixin ):
    count: int
    resultId: Optional[ str ] = None
    # TODO: item structure is unknown: every checked IP returned an empty list
    items: List[ Dict[ str, Any ] ] = field( default_factory=list )
