# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

suspicious_ip/tor_node: response DTOs.
"""
from typing import Any, ClassVar, Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Suspicious_Ip_Tor_Node_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Suspicious_Ip_Tor_Node_Ip_DTO( Response_Mixin ):
    ip: Optional[ str ] = None
    asn: Optional[ str ] = None
    city: Optional[ str ] = None
    region: Optional[ str ] = None
    provider: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Suspicious_Ip_Tor_Node_Address_DTO( Response_Mixin ):
    host: Optional[ str ] = None
    port: Optional[ str ] = None


@dataclass
class Suspicious_Ip_Tor_Node_Exit_Policy_Summary_DTO( Response_Mixin ):
    accept: Optional[ List[ str ] ] = None
    reject: Optional[ List[ str ] ] = None


@dataclass
class Suspicious_Ip_Tor_Node_State_Data_DTO( Response_Mixin ):
    ALIASES: ClassVar[ Dict[ str, str ] ] = { "as_": "as" }

    nickname: str
    fingerprint: str
    running: bool
    as_: Optional[ str ] = None
    asName: Optional[ str ] = None
    contact: Optional[ str ] = None
    platform: Optional[ str ] = None
    version: Optional[ str ] = None
    versionStatus: Optional[ str ] = None
    flags: List[ str ] = field( default_factory=list )
    advertisedBandwidth: int = 0
    consensusWeight: int = 0
    country: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None
    region: Optional[ str ] = None
    regionName: Optional[ str ] = None
    city: Optional[ str ] = None
    cityName: Optional[ str ] = None
    longitude: Optional[ float ] = None
    firstSeen: Optional[ datetime ] = None
    lastSeen: Optional[ datetime ] = None
    lastRestarted: Optional[ datetime ] = None
    lastChangedAddressOrPort: Optional[ datetime ] = None
    dateFirstSeen: Optional[ datetime ] = None
    dateLastSeen: Optional[ datetime ] = None
    dateLastRestarted: Optional[ datetime ] = None
    dateLastChangedAddressOrPort: Optional[ datetime ] = None
    dirAddress: Optional[ Suspicious_Ip_Tor_Node_Address_DTO ] = None
    orAddresses: List[ Suspicious_Ip_Tor_Node_Address_DTO ] = field( default_factory=list )
    exitPolicy: Optional[ List[ str ] ] = None
    exitPolicySummary: Optional[ Suspicious_Ip_Tor_Node_Exit_Policy_Summary_DTO ] = None
    effectiveFamily: Optional[ List[ str ] ] = None
    verifiedHostNames: Optional[ List[ str ] ] = None


@dataclass
class Suspicious_Ip_Tor_Node_State_DTO( Response_Mixin ):
    md5: str
    data: Suspicious_Ip_Tor_Node_State_Data_DTO


@dataclass
class Suspicious_Ip_Tor_Node_Node_DTO( Response_Mixin ):
    createdAt: Optional[ datetime ] = None
    updatedAt: Optional[ datetime ] = None
    dateCreatedAt: Optional[ datetime ] = None
    dateUpdatedAt: Optional[ datetime ] = None
    states: List[ Suspicious_Ip_Tor_Node_State_DTO ] = field( default_factory=list )


@dataclass
class Suspicious_Ip_Tor_Node_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    source: str
    dateFirstSeen: datetime
    dateLastSeen: datetime
    evaluation: Suspicious_Ip_Tor_Node_Evaluation_DTO
    portalLink: Optional[ str ] = None
    ipv4: Optional[ Suspicious_Ip_Tor_Node_Ip_DTO ] = None
    ipv6: Optional[ Suspicious_Ip_Tor_Node_Ip_DTO ] = None
    bind: Optional[ List[ Any ] ] = None
    nodes: List[ Suspicious_Ip_Tor_Node_Node_DTO ] = field( default_factory=list )


@dataclass
class Suspicious_Ip_Tor_Node_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Suspicious_Ip_Tor_Node_Item_DTO ] = field( default_factory=list )
