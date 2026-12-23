# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

attacks/ddos: response DTOs.
"""
from typing import Any, Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Attacks_Ddos_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Attacks_Ddos_Ip_DTO( Response_Mixin ):
    ip: Optional[ str ] = None
    asn: Optional[ str ] = None
    city: Optional[ str ] = None
    region: Optional[ str ] = None
    provider: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Attacks_Ddos_Cnc_DTO( Response_Mixin ):
    cnc: Optional[ str ] = None
    url: Optional[ str ] = None
    domain: Optional[ str ] = None
    port: Optional[ int ] = None
    ipv4: Optional[ Attacks_Ddos_Ip_DTO ] = None
    ipv6: Optional[ Attacks_Ddos_Ip_DTO ] = None


@dataclass
class Attacks_Ddos_Target_DTO( Response_Mixin ):
    ipv4: Optional[ Attacks_Ddos_Ip_DTO ] = None
    url: Optional[ str ] = None
    domain: Optional[ str ] = None
    port: Optional[ int ] = None
    category: Optional[ str ] = None
    domainsCount: int = 0


@dataclass
class Attacks_Ddos_Request_Data_DTO( Response_Mixin ):
    link: Optional[ str ] = None
    headers: Dict[ str, Any ] = field( default_factory=dict )
    headersHash: Optional[ str ] = None
    body: str = ""
    bodyHash: Optional[ str ] = None


@dataclass
class Attacks_Ddos_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    source: str
    dateBegin: datetime
    dateEnd: datetime
    dateReg: datetime
    evaluation: Attacks_Ddos_Evaluation_DTO
    target: Attacks_Ddos_Target_DTO
    oldId: Optional[ str ] = None
    stixGuid: Optional[ str ] = None
    sourceRowId: Optional[ str ] = None
    type: Optional[ str ] = None
    protocol: Optional[ str ] = None
    duration: int = 0
    messageLink: Optional[ str ] = None
    cnc: Optional[ Attacks_Ddos_Cnc_DTO ] = None
    requestData: Optional[ Attacks_Ddos_Request_Data_DTO ] = None
    malware: Optional[ Dict[ str, Any ] ] = None
    threatActor: Optional[ Dict[ str, Any ] ] = None


@dataclass
class Attacks_Ddos_Search_Settings_DTO( Response_Mixin ):
    tags: List[ str ] = field( default_factory=list )
    fields: List[ str ] = field( default_factory=list )
    sorts: List[ str ] = field( default_factory=list )


@dataclass
class Attacks_Ddos_Settings_DTO( Response_Mixin ):
    search: Optional[ Attacks_Ddos_Search_Settings_DTO ] = None


@dataclass
class Attacks_Ddos_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    settings: Optional[ Attacks_Ddos_Settings_DTO ] = None
    items: List[ Attacks_Ddos_Item_DTO ] = field( default_factory=list )
