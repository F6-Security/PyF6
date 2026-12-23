# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/breached: response DTOs.
"""
from typing import Any, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Compromised_Breached_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Compromised_Breached_Add_Info_DTO( Response_Mixin ):
    clearPhone: List[ str ] = field( default_factory=list )
    emailDomain: List[ str ] = field( default_factory=list )


@dataclass
class Compromised_Breached_Item_DTO( Response_Mixin ):
    seqUpdate: int
    leakName: str
    evaluation: Compromised_Breached_Evaluation_DTO
    id: List[ str ] = field( default_factory=list )
    description: Optional[ str ] = None
    email: List[ str ] = field( default_factory=list )
    password: List[ Any ] = field( default_factory=list )
    taName: List[ str ] = field( default_factory=list )
    downloadLinkList: List[ str ] = field( default_factory=list )
    addInfo: Optional[ Compromised_Breached_Add_Info_DTO ] = None
    leakPublished: Optional[ datetime ] = None
    uploadTime: Optional[ datetime ] = None
    updateTime: Optional[ datetime ] = None


@dataclass
class Compromised_Breached_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Compromised_Breached_Item_DTO ] = field( default_factory=list )
