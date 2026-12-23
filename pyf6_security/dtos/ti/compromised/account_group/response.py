# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/account_group: response DTOs.
"""
from typing import Any, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Compromised_Account_Group_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Compromised_Account_Group_Ip_DTO( Response_Mixin ):
    ip: Optional[ str ] = None
    asn: Optional[ str ] = None
    city: Optional[ str ] = None
    region: Optional[ str ] = None
    provider: Optional[ str ] = None
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Compromised_Account_Group_Parsed_Login_DTO( Response_Mixin ):
    domain: Optional[ str ] = None
    ip: Optional[ str ] = None


@dataclass
class Compromised_Account_Group_Service_DTO( Response_Mixin ):
    domain: Optional[ str ] = None
    host: Optional[ str ] = None
    url: Optional[ str ] = None
    ip: Optional[ str ] = None


@dataclass
class Compromised_Account_Group_Cnc_DTO( Response_Mixin ):
    cnc: Optional[ str ] = None
    url: Optional[ str ] = None
    domain: Optional[ str ] = None
    ipv4: Optional[ Compromised_Account_Group_Ip_DTO ] = None
    ipv6: Optional[ Compromised_Account_Group_Ip_DTO ] = None


@dataclass
class Compromised_Account_Group_Client_DTO( Response_Mixin ):
    ipv4: Optional[ Compromised_Account_Group_Ip_DTO ] = None
    ipv6: Optional[ Compromised_Account_Group_Ip_DTO ] = None


@dataclass
class Compromised_Account_Group_Source_DTO( Response_Mixin ):
    id: Optional[ str ] = None
    type: Optional[ str ] = None
    idType: Optional[ str ] = None


@dataclass
class Compromised_Account_Group_Malware_DTO( Response_Mixin ):
    id: str
    name: str
    stixGuid: Optional[ str ] = None


@dataclass
class Compromised_Account_Group_Threat_Actor_DTO( Response_Mixin ):
    id: str
    name: str
    stixGuid: Optional[ str ] = None
    isAPT: Optional[ bool ] = None


@dataclass
class Compromised_Account_Group_Indexed_Data_DTO( Response_Mixin ):
    av: Optional[ str ] = None
    screen: Optional[ str ] = None
    malware_path: Optional[ str ] = None
    bssid: Optional[ str ] = None
    build: Optional[ str ] = None
    stealer_version: Optional[ str ] = None
    utc: Optional[ str ] = None
    locale: Optional[ str ] = None
    domain: Optional[ str ] = None
    username: Optional[ str ] = None
    guid: Optional[ str ] = None
    hwid: Optional[ str ] = None
    os_raw: Optional[ str ] = None
    os_clear: Optional[ str ] = None
    arch: Optional[ str ] = None
    pcname: Optional[ str ] = None
    zip: Optional[ str ] = None
    country: Optional[ str ] = None
    city: Optional[ str ] = None


@dataclass
class Compromised_Account_Group_Additional_Data_DTO( Response_Mixin ):
    indexed: Optional[ Compromised_Account_Group_Indexed_Data_DTO ] = None
    raw: Optional[ str ] = None


@dataclass
class Compromised_Account_Group_Event_DTO( Response_Mixin ):
    id: str
    dateDetected: datetime
    oldId: Optional[ str ] = None
    stixGuid: Optional[ str ] = None
    dateCompromised: Optional[ datetime ] = None
    cnc: Optional[ Compromised_Account_Group_Cnc_DTO ] = None
    client: Optional[ Compromised_Account_Group_Client_DTO ] = None
    source: Optional[ Compromised_Account_Group_Source_DTO ] = None
    malware: Optional[ Compromised_Account_Group_Malware_DTO ] = None
    threatActor: Optional[ Compromised_Account_Group_Threat_Actor_DTO ] = None
    person: Optional[ Any ] = None
    additionalData: Optional[ Compromised_Account_Group_Additional_Data_DTO ] = None


@dataclass
class Compromised_Account_Group_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    login: str
    password: str
    dateFirstSeen: datetime
    dateLastSeen: datetime
    eventCount: int
    evaluation: Compromised_Account_Group_Evaluation_DTO
    port: Optional[ int ] = None
    dateFirstCompromised: Optional[ datetime ] = None
    dateLastCompromised: Optional[ datetime ] = None
    parsedLogin: Optional[ Compromised_Account_Group_Parsed_Login_DTO ] = None
    service: Optional[ Compromised_Account_Group_Service_DTO ] = None
    events: List[ Compromised_Account_Group_Event_DTO ] = field( default_factory=list )
    silentInsert: Optional[ bool ] = None
    malware: List[ Compromised_Account_Group_Malware_DTO ] = field( default_factory=list )
    threatActor: List[ Compromised_Account_Group_Threat_Actor_DTO ] = field( default_factory=list )
    source: List[ Compromised_Account_Group_Source_DTO ] = field( default_factory=list )
    sourceType: List[ str ] = field( default_factory=list )
    sourceId: List[ str ] = field( default_factory=list )


@dataclass
class Compromised_Account_Group_Search_Settings_DTO( Response_Mixin ):
    tags: List[ str ] = field( default_factory=list )
    fields: List[ str ] = field( default_factory=list )
    sorts: List[ str ] = field( default_factory=list )


@dataclass
class Compromised_Account_Group_Settings_DTO( Response_Mixin ):
    search: Optional[ Compromised_Account_Group_Search_Settings_DTO ] = None


@dataclass
class Compromised_Account_Group_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    settings: Optional[ Compromised_Account_Group_Settings_DTO ] = None
    items: List[ Compromised_Account_Group_Item_DTO ] = field( default_factory=list )
