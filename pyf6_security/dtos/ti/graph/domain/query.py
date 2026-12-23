# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

graph/domain: query parameters DTO.
"""
from dataclasses import dataclass

from ....mixins import Query_Mixin


# GET /api/v2/utils/graph/domain
# domain=mail.yandex.ru
# returns 404 {"code": 404, "message": "Not Found"} for an unknown domain

@dataclass
class Graph_Domain_Q_DTO( Query_Mixin ):
    domain: str
