# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

attacks/phishing_group: response DTOs.
"""
from typing import Any, Dict, List, Optional
from datetime import date, datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Attacks_Phishing_Group_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str = ""
    credibility: int = 0
    reliability: int = 0
    severity: str = ""
    tlp: str = ""
    ttl: Optional[ int ] = None


@dataclass
class Attacks_Phishing_Group_Date_DTO( Response_Mixin ):
    added: Optional[ datetime ] = None
    detected: Optional[ datetime ] = None
    updated: Optional[ datetime ] = None
    blocked: Optional[ datetime ] = None
    blockedIndexed: Optional[ datetime ] = None


@dataclass
class Attacks_Phishing_Group_Domain_Info_DTO( Response_Mixin ):
    domain: str
    domainPuny: str = ""
    tld: str = ""
    title: str = ""
    category: Optional[ str ] = None
    registrar: Optional[ str ] = None
    registered: Optional[ datetime ] = None
    expirationDate: Optional[ datetime ] = None


@dataclass
class Attacks_Phishing_Group_Ip_DTO( Response_Mixin ):
    ip: str = ""
    provider: str = ""
    countryCode: Optional[ str ] = None
    countryName: Optional[ str ] = None


@dataclass
class Attacks_Phishing_Group_Url_Ip_DTO( Response_Mixin ):
    ip: str = ""
    provider: str = ""
    country_code: str = ""


@dataclass
class Attacks_Phishing_Group_Screen_DTO( Response_Mixin ):
    filename: str = ""
    filetype: str = ""
    mime: str = ""
    hashSha256: str = ""
    fileHashMd5: str = ""


@dataclass
class Attacks_Phishing_Group_Screen_Group_DTO( Response_Mixin ):
    icon: Optional[ Attacks_Phishing_Group_Screen_DTO ] = None
    pageHtml: Optional[ Attacks_Phishing_Group_Screen_DTO ] = None
    pageScreen: Optional[ Attacks_Phishing_Group_Screen_DTO ] = None


@dataclass
class Attacks_Phishing_Group_Phishing_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    url: str
    status: int
    date: Attacks_Phishing_Group_Date_DTO
    url_puny: str = ""
    ip: Optional[ Attacks_Phishing_Group_Url_Ip_DTO ] = None
    screenGroup: Optional[ Attacks_Phishing_Group_Screen_Group_DTO ] = None
    userAgents: Optional[ List[ Any ] ] = None
    countries: Optional[ List[ Any ] ] = None
    renderedUrls: Optional[ List[ Any ] ] = None
    source: Optional[ List[ Any ] ] = None


@dataclass
class Attacks_Phishing_Group_Threat_Actor_DTO( Response_Mixin ):
    id: str = ""
    name: str = ""
    nameIndexed: str = ""
    isAPT: bool = False


@dataclass
class Attacks_Phishing_Group_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    brand: str
    domain: str
    status: int
    countPhishing: int
    falsePositive: bool
    whitelist: bool
    date: Attacks_Phishing_Group_Date_DTO
    domainInfo: Attacks_Phishing_Group_Domain_Info_DTO
    evaluation: Attacks_Phishing_Group_Evaluation_DTO
    domainTitle: str = ""
    groupLifetime: int = 0
    urlListLink: str = ""
    threatActor: Optional[ Attacks_Phishing_Group_Threat_Actor_DTO ] = None
    phishing: List[ Attacks_Phishing_Group_Phishing_DTO ] = field( default_factory=list )
    ip: Optional[ List[ Attacks_Phishing_Group_Ip_DTO ] ] = None
    objective: Optional[ List[ Any ] ] = None
    phishingKitArray: Optional[ List[ Any ] ] = None
    screenshot: Optional[ Dict[ str, Any ] ] = None
    signature: Optional[ Dict[ str, Any ] ] = None
    source: Optional[ List[ Any ] ] = None
    uniqueTitles: Optional[ List[ str ] ] = None


@dataclass
class Attacks_Phishing_Group_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Attacks_Phishing_Group_Item_DTO ] = field( default_factory=list )
