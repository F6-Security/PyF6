# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

hi/open_threat: response DTOs.
"""
from typing import Any, ClassVar, Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Hi_Open_Threat_Author_DTO( Response_Mixin ):
    name: str
    screenName: str
    userId: str
    profileUrl: str


@dataclass
class Hi_Open_Threat_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Hi_Open_Threat_Country_DTO( Response_Mixin ):
    country: str
    countryCode: str


@dataclass
class Hi_Open_Threat_Cve_DTO( Response_Mixin ):
    id: str
    datePublished: datetime
    dateModified: datetime
    evaluation: Hi_Open_Threat_Evaluation_DTO
    vendors: Optional[ List[ str ] ] = None
    products: Optional[ List[ str ] ] = None


@dataclass
class Hi_Open_Threat_Domain_DTO( Response_Mixin ):
    value: str
    tags: Optional[ List[ str ] ] = None


@dataclass
class Hi_Open_Threat_File_Hashes_DTO( Response_Mixin ):
    md5: str = ""
    sha1: str = ""
    sha256: str = ""
    sha512: str = ""


@dataclass
class Hi_Open_Threat_File_DTO( Response_Mixin ):
    value: str
    name: str
    size: int
    hashes: Hi_Open_Threat_File_Hashes_DTO
    tags: Optional[ List[ str ] ] = None


@dataclass
class Hi_Open_Threat_Ip_DTO( Response_Mixin ):
    ip: str
    port: str
    tags: Optional[ List[ str ] ] = None


@dataclass
class Hi_Open_Threat_Malware_DTO( Response_Mixin ):
    ALIASES: ClassVar[ Dict[ str, str ] ] = { "class_": "class" }

    id: str
    name: str
    class_: Optional[ str ] = None
    threatLevel: Optional[ str ] = None
    category: Optional[ List[ str ] ] = None
    platform: Optional[ List[ str ] ] = None


@dataclass
class Hi_Open_Threat_Data_DTO( Response_Mixin ):
    countries: Optional[ List[ Hi_Open_Threat_Country_DTO ] ] = None
    companyTags: Optional[ List[ Any ] ] = None
    cryptoWallets: Optional[ List[ Any ] ] = None
    cve: Optional[ List[ Hi_Open_Threat_Cve_DTO ] ] = None
    domains: Optional[ List[ Hi_Open_Threat_Domain_DTO ] ] = None
    emails: Optional[ List[ str ] ] = None
    files: Optional[ List[ Hi_Open_Threat_File_DTO ] ] = None
    hashes: Optional[ List[ Any ] ] = None
    ip: Optional[ List[ Hi_Open_Threat_Ip_DTO ] ] = None
    malware: Optional[ List[ Hi_Open_Threat_Malware_DTO ] ] = None
    pdbPaths: Optional[ List[ Any ] ] = None
    rules: Optional[ List[ Any ] ] = None
    tags: Optional[ List[ str ] ] = None
    telegramApiKeys: Optional[ List[ Any ] ] = None


@dataclass
class Hi_Open_Threat_Threat_Actor_DTO( Response_Mixin ):
    id: str
    name: str


@dataclass
class Hi_Open_Threat_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    title: str
    text: str
    link: str
    source: str
    sourceType: str
    createdAt: datetime
    updatedAt: datetime
    dateDetected: datetime
    detected: datetime
    author: Hi_Open_Threat_Author_DTO
    data: Hi_Open_Threat_Data_DTO
    evaluation: Hi_Open_Threat_Evaluation_DTO
    original: str = ""
    threatActors: Optional[ List[ Hi_Open_Threat_Threat_Actor_DTO ] ] = None


@dataclass
class Hi_Open_Threat_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Hi_Open_Threat_Item_DTO ] = field( default_factory=list )
