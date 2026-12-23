# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

osi/public_leak: response DTOs.
"""
from typing import Any, Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Osi_Public_Leak_Evaluation_DTO( Response_Mixin ):
    admiralty_code: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Osi_Public_Leak_Link_DTO( Response_Mixin ):
    link: str
    hash: Optional[ str ] = None
    title: Optional[ str ] = None
    author: Optional[ str ] = None
    source: Optional[ str ] = None
    itemSource: Optional[ str ] = None
    size: Optional[ int ] = None
    status: Optional[ int ] = None
    sequenceUpdate: Optional[ int ] = None
    dateDetected: Optional[ datetime ] = None
    datePublished: Optional[ datetime ] = None


@dataclass
class Osi_Public_Leak_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    hash: str
    data: str
    created: datetime
    updated: datetime
    evaluation: Osi_Public_Leak_Evaluation_DTO
    language: Optional[ str ] = None
    linkList: List[ Osi_Public_Leak_Link_DTO ] = field( default_factory=list )
    matches: Dict[ str, Dict[ str, List[ str ] ] ] = field( default_factory=dict )
    bind: List[ Any ] = field( default_factory=list )


@dataclass
class Osi_Public_Leak_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Osi_Public_Leak_Item_DTO ] = field( default_factory=list )
