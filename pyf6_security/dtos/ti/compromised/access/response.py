# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/access: response DTOs.
"""
from typing import Any, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Compromised_Access_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Compromised_Access_Ip_DTO( Response_Mixin ):
    ip: Optional[ str ] = None
    asn: Optional[ str ] = None
    city: Optional[ str ] = None
    region: Optional[ str ] = None
    provider: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Compromised_Access_Geo_DTO( Response_Mixin ):
    zip: Optional[ str ] = None
    city: Optional[ str ] = None
    state: Optional[ str ] = None
    region: Optional[ str ] = None
    country: Optional[ str ] = None


@dataclass
class Compromised_Access_Device_DTO( Response_Mixin ):
    os: Optional[ str ] = None
    browser: Optional[ str ] = None
    userAgent: Optional[ str ] = None
    systemName: Optional[ str ] = None
    description: Optional[ str ] = None


@dataclass
class Compromised_Access_Target_DTO( Response_Mixin ):
    host: Optional[ str ] = None
    domain: Optional[ str ] = None
    provider: Optional[ str ] = None
    ipv4: Optional[ Compromised_Access_Ip_DTO ] = None
    ipv6: Optional[ Compromised_Access_Ip_DTO ] = None
    geo: Optional[ Compromised_Access_Geo_DTO ] = None
    device: Optional[ Compromised_Access_Device_DTO ] = None


@dataclass
class Compromised_Access_Source_Info_DTO( Response_Mixin ):
    name: Optional[ str ] = None
    externalId: Optional[ str ] = None
    seller: Optional[ str ] = None


@dataclass
class Compromised_Access_Cnc_DTO( Response_Mixin ):
    cnc: Optional[ str ] = None
    url: Optional[ str ] = None
    domain: Optional[ str ] = None
    port: Optional[ int ] = None
    proto: Optional[ str ] = None
    ipv4: Optional[ Compromised_Access_Ip_DTO ] = None
    ipv6: Optional[ Compromised_Access_Ip_DTO ] = None


@dataclass
class Compromised_Access_Price_DTO( Response_Mixin ):
    currency: Optional[ str ] = None
    value: Optional[ float ] = None


@dataclass
class Compromised_Access_Malware_DTO( Response_Mixin ):
    id: str
    name: str


@dataclass
class Compromised_Access_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    type: str
    dateDetected: datetime
    evaluation: Compromised_Access_Evaluation_DTO
    techSeqUpdate: Optional[ int ] = None
    sourceDbId: Optional[ str ] = None
    description: Optional[ str ] = None
    accessType: Optional[ str ] = None
    cms: Optional[ str ] = None
    industries: List[ Any ] = field( default_factory=list )
    rawData: Optional[ str ] = None
    rawDataHighlighted: Optional[ str ] = None
    dateCompromised: Optional[ datetime ] = None
    target: Optional[ Compromised_Access_Target_DTO ] = None
    sourceInfo: Optional[ Compromised_Access_Source_Info_DTO ] = None
    sourceLink: Optional[ str ] = None
    cnc: Optional[ Compromised_Access_Cnc_DTO ] = None
    price: Optional[ Compromised_Access_Price_DTO ] = None
    malware: Optional[ Compromised_Access_Malware_DTO ] = None


@dataclass
class Compromised_Access_Search_Settings_DTO( Response_Mixin ):
    tags: List[ str ] = field( default_factory=list )
    fields: List[ str ] = field( default_factory=list )
    sorts: List[ str ] = field( default_factory=list )


@dataclass
class Compromised_Access_Settings_DTO( Response_Mixin ):
    search: Optional[ Compromised_Access_Search_Settings_DTO ] = None


@dataclass
class Compromised_Access_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    settings: Optional[ Compromised_Access_Settings_DTO ] = None
    items: List[ Compromised_Access_Item_DTO ] = field( default_factory=list )
