# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

attacks/deface: response DTOs.
"""
from typing import List, Optional
from datetime import date, datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Attacks_Deface_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Attacks_Deface_Ip_DTO( Response_Mixin ):
    ip: Optional[ str ] = None
    asn: Optional[ str ] = None
    city: Optional[ str ] = None
    region: Optional[ str ] = None
    provider: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Attacks_Deface_Threat_Actor_DTO( Response_Mixin ):
    id: Optional[ str ] = None
    name: Optional[ str ] = None
    isAPT: Optional[ bool ] = None
    countryName: Optional[ str ] = None
    stixGuid: Optional[ str ] = None


@dataclass
class Attacks_Deface_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    date: datetime
    tsCreate: datetime
    url: str
    siteUrl: str
    mirrorLink: str
    source: str
    providerDomain: str
    targetDomain: str
    evaluation: Attacks_Deface_Evaluation_DTO
    portalLink: str = ""
    targetDomainProvider: Optional[ str ] = None
    targetIp: Optional[ Attacks_Deface_Ip_DTO ] = None
    threatActor: Optional[ Attacks_Deface_Threat_Actor_DTO ] = None
    contacts: Optional[ List[ str ] ] = None


@dataclass
class Attacks_Deface_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Attacks_Deface_Item_DTO ] = field( default_factory=list )
