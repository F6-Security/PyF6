# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

graph/ip: query parameters DTO.
"""
from dataclasses import dataclass

from ....mixins import Query_Mixin


# GET /api/v2/graph_tools/ip
# q=8.8.8.8

@dataclass
class Graph_Ip_Q_DTO( Query_Mixin ):
    q: str
