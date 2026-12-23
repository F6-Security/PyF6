# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/masked_card: response DTOs.
"""
from typing import Any, List, Optional
from datetime import date, datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Compromised_Masked_Card_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Compromised_Masked_Card_Ip_DTO( Response_Mixin ):
    ip: Optional[ str ] = None
    asn: Optional[ str ] = None
    city: Optional[ str ] = None
    region: Optional[ str ] = None
    provider: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Compromised_Masked_Card_Issuer_DTO( Response_Mixin ):
    issuer: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Compromised_Masked_Card_Card_Info_DTO( Response_Mixin ):
    number: str
    type: Optional[ str ] = None
    system: Optional[ str ] = None
    issuer: Optional[ Compromised_Masked_Card_Issuer_DTO ] = None
    bin: List[ str ] = field( default_factory=list )
    cvv: Optional[ str ] = None
    dump: Optional[ str ] = None
    pin: Optional[ str ] = None
    validThru: Optional[ str ] = None
    validThruDate: Optional[ date ] = None


@dataclass
class Compromised_Masked_Card_Client_DTO( Response_Mixin ):
    ipv4: Optional[ Compromised_Masked_Card_Ip_DTO ] = None
    ipv6: Optional[ Compromised_Masked_Card_Ip_DTO ] = None


@dataclass
class Compromised_Masked_Card_Cnc_DTO( Response_Mixin ):
    cnc: Optional[ str ] = None
    url: Optional[ str ] = None
    domain: Optional[ str ] = None
    ipv4: Optional[ Compromised_Masked_Card_Ip_DTO ] = None
    ipv6: Optional[ Compromised_Masked_Card_Ip_DTO ] = None


@dataclass
class Compromised_Masked_Card_Malware_DTO( Response_Mixin ):
    id: str
    name: str
    stixGuid: Optional[ str ] = None


@dataclass
class Compromised_Masked_Card_Threat_Actor_DTO( Response_Mixin ):
    id: str
    name: str
    stixGuid: Optional[ str ] = None
    isAPT: Optional[ bool ] = None
    country: Optional[ str ] = None


@dataclass
class Compromised_Masked_Card_Owner_DTO( Response_Mixin ):
    name: Optional[ str ] = None
    email: Optional[ str ] = None
    phone: Optional[ str ] = None
    birthday: Optional[ str ] = None
    passport: Optional[ str ] = None
    taxNumber: Optional[ str ] = None
    address: Optional[ str ] = None
    city: Optional[ str ] = None
    state: Optional[ str ] = None
    zip: Optional[ str ] = None
    countryCode: Optional[ str ] = None


@dataclass
class Compromised_Masked_Card_Price_DTO( Response_Mixin ):
    currency: str
    value: float


@dataclass
class Compromised_Masked_Card_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    isDump: bool
    isMasked: bool
    dateDetected: datetime
    dateCompromised: datetime
    sourceType: str
    cardInfo: Compromised_Masked_Card_Card_Info_DTO
    evaluation: Compromised_Masked_Card_Evaluation_DTO
    baseName: Optional[ str ] = None
    isExpired: Optional[ bool ] = None
    sourceLink: str = ""
    client: Optional[ Compromised_Masked_Card_Client_DTO ] = None
    cnc: Optional[ Compromised_Masked_Card_Cnc_DTO ] = None
    price: Optional[ Compromised_Masked_Card_Price_DTO ] = None
    malware: Optional[ Compromised_Masked_Card_Malware_DTO ] = None
    threatActor: Optional[ Compromised_Masked_Card_Threat_Actor_DTO ] = None
    owner: Optional[ Compromised_Masked_Card_Owner_DTO ] = None
    track: Optional[ List[ Any ] ] = None


@dataclass
class Compromised_Masked_Card_Search_Settings_DTO( Response_Mixin ):
    tags: List[ str ] = field( default_factory=list )
    fields: List[ str ] = field( default_factory=list )
    sorts: List[ str ] = field( default_factory=list )


@dataclass
class Compromised_Masked_Card_Settings_DTO( Response_Mixin ):
    search: Optional[ Compromised_Masked_Card_Search_Settings_DTO ] = None


@dataclass
class Compromised_Masked_Card_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    settings: Optional[ Compromised_Masked_Card_Settings_DTO ] = None
    items: List[ Compromised_Masked_Card_Item_DTO ] = field( default_factory=list )
