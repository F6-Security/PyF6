# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

suspicious_ip/socks_proxy: response DTOs.
"""
from typing import Any, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Suspicious_Ip_Socks_Proxy_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Suspicious_Ip_Socks_Proxy_Ip_DTO( Response_Mixin ):
    ip: Optional[ str ] = None
    asn: Optional[ str ] = None
    city: Optional[ str ] = None
    region: Optional[ str ] = None
    provider: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Suspicious_Ip_Socks_Proxy_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    source: str
    dateDetected: datetime
    dateFirstSeen: datetime
    dateLastSeen: datetime
    evaluation: Suspicious_Ip_Socks_Proxy_Evaluation_DTO
    oldId: Optional[ str ] = None
    stixGuid: Optional[ str ] = None
    portalLink: Optional[ str ] = None
    ipv4: Optional[ Suspicious_Ip_Socks_Proxy_Ip_DTO ] = None
    ipv6: Optional[ Suspicious_Ip_Socks_Proxy_Ip_DTO ] = None
    bind: Optional[ List[ Any ] ] = None


@dataclass
class Suspicious_Ip_Socks_Proxy_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Suspicious_Ip_Socks_Proxy_Item_DTO ] = field( default_factory=list )
