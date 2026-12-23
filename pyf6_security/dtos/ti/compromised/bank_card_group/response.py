# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/bank_card_group: response DTOs.
"""
from typing import Any, List, Optional
from datetime import date, datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Compromised_Bank_Card_Group_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Compromised_Bank_Card_Group_Ip_DTO( Response_Mixin ):
    ip: Optional[ str ] = None
    asn: Optional[ str ] = None
    city: Optional[ str ] = None
    region: Optional[ str ] = None
    provider: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Compromised_Bank_Card_Group_Issuer_DTO( Response_Mixin ):
    issuer: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Compromised_Bank_Card_Group_Card_Info_DTO( Response_Mixin ):
    number: str
    type: Optional[ str ] = None
    system: Optional[ str ] = None
    issuer: Optional[ Compromised_Bank_Card_Group_Issuer_DTO ] = None
    bin: List[ str ] = field( default_factory=list )


@dataclass
class Compromised_Bank_Card_Group_Event_Card_Info_DTO( Response_Mixin ):
    cvv: Optional[ str ] = None
    dump: Optional[ str ] = None
    pin: Optional[ str ] = None
    validThru: Optional[ str ] = None
    validThruDate: Optional[ date ] = None


@dataclass
class Compromised_Bank_Card_Group_Client_DTO( Response_Mixin ):
    ipv4: Optional[ Compromised_Bank_Card_Group_Ip_DTO ] = None
    ipv6: Optional[ Compromised_Bank_Card_Group_Ip_DTO ] = None


@dataclass
class Compromised_Bank_Card_Group_Cnc_DTO( Response_Mixin ):
    cnc: Optional[ str ] = None
    url: Optional[ str ] = None
    domain: Optional[ str ] = None
    port: Optional[ int ] = None
    proto: Optional[ str ] = None
    stixGuid: Optional[ str ] = None
    ipv4: Optional[ Compromised_Bank_Card_Group_Ip_DTO ] = None
    ipv6: Optional[ Compromised_Bank_Card_Group_Ip_DTO ] = None


@dataclass
class Compromised_Bank_Card_Group_Malware_DTO( Response_Mixin ):
    id: str
    name: str
    stixGuid: Optional[ str ] = None


@dataclass
class Compromised_Bank_Card_Group_Threat_Actor_DTO( Response_Mixin ):
    id: str
    name: str
    stixGuid: Optional[ str ] = None
    isAPT: Optional[ bool ] = None


@dataclass
class Compromised_Bank_Card_Group_Owner_DTO( Response_Mixin ):
    name: Optional[ str ] = None
    email: Optional[ str ] = None
    phone: Optional[ str ] = None
    birthday: Optional[ str ] = None
    passport: Optional[ str ] = None
    taxNumber: Optional[ str ] = None
    address: Optional[ str ] = None
    city: Optional[ str ] = None
    state: Optional[ str ] = None
    region: Optional[ str ] = None
    zip: Optional[ str ] = None
    countryCode: Optional[ str ] = None


@dataclass
class Compromised_Bank_Card_Group_Price_DTO( Response_Mixin ):
    currency: str
    value: float


@dataclass
class Compromised_Bank_Card_Group_Source_DTO( Response_Mixin ):
    id: Optional[ str ] = None
    type: Optional[ str ] = None
    idType: Optional[ str ] = None


@dataclass
class Compromised_Bank_Card_Group_Event_DTO( Response_Mixin ):
    id: str
    dateDetected: datetime
    isDump: bool
    isExpired: bool
    cardInfo: Compromised_Bank_Card_Group_Event_Card_Info_DTO
    # null for some card shop events
    dateCompromised: Optional[ datetime ] = None
    oldId: Optional[ str ] = None
    externalId: Optional[ str ] = None
    client: Optional[ Compromised_Bank_Card_Group_Client_DTO ] = None
    cnc: Optional[ Compromised_Bank_Card_Group_Cnc_DTO ] = None
    price: Optional[ Compromised_Bank_Card_Group_Price_DTO ] = None
    malware: Optional[ Compromised_Bank_Card_Group_Malware_DTO ] = None
    threatActor: Optional[ Compromised_Bank_Card_Group_Threat_Actor_DTO ] = None
    owner: Optional[ Compromised_Bank_Card_Group_Owner_DTO ] = None
    source: Optional[ Compromised_Bank_Card_Group_Source_DTO ] = None
    track: Optional[ List[ Any ] ] = None


@dataclass
class Compromised_Bank_Card_Group_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    cardInfo: Compromised_Bank_Card_Group_Card_Info_DTO
    eventCount: int
    dateFirstSeen: datetime
    dateLastSeen: datetime
    evaluation: Compromised_Bank_Card_Group_Evaluation_DTO
    stixGuid: Optional[ str ] = None
    baseName: Optional[ str ] = None
    serviceCode: Optional[ str ] = None
    isMasked: bool = False
    silentInsert: Optional[ bool ] = None
    events: List[ Compromised_Bank_Card_Group_Event_DTO ] = field( default_factory=list )
    dateFirstCompromised: Optional[ datetime ] = None
    dateLastCompromised: Optional[ datetime ] = None
    malware: List[ Compromised_Bank_Card_Group_Malware_DTO ] = field( default_factory=list )
    threatActor: List[ Compromised_Bank_Card_Group_Threat_Actor_DTO ] = field( default_factory=list )
    source: List[ Compromised_Bank_Card_Group_Source_DTO ] = field( default_factory=list )
    sourceType: List[ str ] = field( default_factory=list )
    sourceId: List[ str ] = field( default_factory=list )


@dataclass
class Compromised_Bank_Card_Group_Search_Settings_DTO( Response_Mixin ):
    tags: List[ str ] = field( default_factory=list )
    fields: List[ str ] = field( default_factory=list )
    sorts: List[ str ] = field( default_factory=list )


@dataclass
class Compromised_Bank_Card_Group_Settings_DTO( Response_Mixin ):
    search: Optional[ Compromised_Bank_Card_Group_Search_Settings_DTO ] = None


@dataclass
class Compromised_Bank_Card_Group_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    settings: Optional[ Compromised_Bank_Card_Group_Settings_DTO ] = None
    items: List[ Compromised_Bank_Card_Group_Item_DTO ] = field( default_factory=list )
