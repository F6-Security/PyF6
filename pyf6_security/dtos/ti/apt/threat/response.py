# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

apt/threat: response DTOs.
"""
from typing import Any, ClassVar, Dict, List, Optional
from datetime import date, datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Apt_Threat_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Apt_Threat_Contact_DTO( Response_Mixin ):
    account: str
    type: Optional[ str ] = None
    service: Optional[ str ] = None
    flag: Optional[ str ] = None


@dataclass
class Apt_Threat_Cve_Product_DTO( Response_Mixin ):
    vendor: str
    product: str


@dataclass
class Apt_Threat_Cve_DTO( Response_Mixin ):
    name: str
    datePublished: datetime
    dateModified: datetime
    evaluation: Apt_Threat_Evaluation_DTO
    products: List[ Apt_Threat_Cve_Product_DTO ] = field( default_factory=list )


@dataclass
class Apt_Threat_File_DTO( Response_Mixin ):
    hash: str
    mime: str
    name: str
    size: int


@dataclass
class Apt_Threat_Forum_Account_DTO( Response_Mixin ):
    nickname: str
    url: str
    messageCount: Optional[ int ] = None
    registeredAt: Optional[ date ] = None


@dataclass
class Apt_Threat_History_Editor_DTO( Response_Mixin ):
    id: Optional[ str ] = None


@dataclass
class Apt_Threat_History_DTO( Response_Mixin ):
    date: datetime
    editor: Apt_Threat_History_Editor_DTO


@dataclass
class Apt_Threat_Indicator_Malware_Relationship_DTO( Response_Mixin ):
    indicatorId: str
    malwareId: str


@dataclass
class Apt_Threat_Indicator_Relationship_DTO( Response_Mixin ):
    sourceId: str
    targetId: str


@dataclass
class Apt_Threat_Malware_DTO( Response_Mixin ):
    ALIASES: ClassVar[ Dict[ str, str ] ] = { "class_": "class" }

    id: str
    name: str
    class_: Optional[ str ] = None
    threatLevel: Optional[ str ] = None
    stixGuid: Optional[ str ] = None
    category: List[ str ] = field( default_factory=list )
    platform: List[ str ] = field( default_factory=list )


@dataclass
class Apt_Threat_Indicator_Hashes_DTO( Response_Mixin ):
    md4: str = ""
    md5: str = ""
    md6: str = ""
    sha1: str = ""
    sha224: str = ""
    sha256: str = ""
    sha384: str = ""
    sha512: str = ""
    ripemd160: str = ""
    whirlpool: str = ""
    imphash: str = ""
    ssdeep: str = ""


@dataclass
class Apt_Threat_Indicator_Params_DTO( Response_Mixin ):
    # type == "network"
    domain: Optional[ str ] = None
    url: Optional[ str ] = None
    ipv4: Optional[ List[ str ] ] = None
    ipv6: Optional[ List[ str ] ] = None
    ssl: Optional[ List[ Any ] ] = None
    # type == "file"
    name: Optional[ str ] = None
    nameList: Optional[ List[ str ] ] = None
    size: Optional[ int ] = None
    hashes: Optional[ Apt_Threat_Indicator_Hashes_DTO ] = None


@dataclass
class Apt_Threat_Indicator_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    type: str
    deleted: bool
    dateFirstSeen: date
    dateLastSeen: date
    params: Apt_Threat_Indicator_Params_DTO
    description: Optional[ str ] = None
    attributes: Optional[ Dict[ str, Any ] ] = None
    # type == "network"
    domain: Optional[ str ] = None
    url: Optional[ str ] = None
    ip: Optional[ List[ str ] ] = None
    # type == "file"
    fileName: Optional[ str ] = None
    hash: Optional[ List[ str ] ] = None
    hasPolygonReport: Optional[ bool ] = None
    malwareIdList: Optional[ List[ str ] ] = None
    malwareList: List[ Apt_Threat_Malware_DTO ] = field( default_factory=list )
    langs: List[ str ] = field( default_factory=list )
    sources: List[ str ] = field( default_factory=list )


@dataclass
class Apt_Threat_Mitre_Params_DTO( Response_Mixin ):
    data: Optional[ str ] = None
    sampleList: List[ str ] = field( default_factory=list )


@dataclass
class Apt_Threat_Mitre_DTO( Response_Mixin ):
    mitreId: str
    attackPatternId: str
    attackTactic: str
    attackType: str
    params: Apt_Threat_Mitre_Params_DTO
    id: Optional[ str ] = None


@dataclass
class Apt_Threat_Related_Threat_Actor_DTO( Response_Mixin ):
    id: str
    name: str
    isAPT: bool
    type: str


@dataclass
class Apt_Threat_Source_DTO( Response_Mixin ):
    id: str
    datePublished: Optional[ date ] = None


@dataclass
class Apt_Threat_Targeted_Company_DTO( Response_Mixin ):
    isExternal: bool
    id: Optional[ str ] = None
    name: Optional[ str ] = None


@dataclass
class Apt_Threat_Threat_Actor_DTO( Response_Mixin ):
    id: str
    name: str
    isAPT: bool
    country: Optional[ str ] = None
    stixGuid: Optional[ str ] = None


@dataclass
class Apt_Threat_Tool_DTO( Response_Mixin ):
    id: str
    name: str


@dataclass
class Apt_Threat_Report_Rating_DTO( Response_Mixin ):
    like: List[ str ] = field( default_factory=list )
    dislike: List[ str ] = field( default_factory=list )


@dataclass
class Apt_Threat_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    type: str
    deleted: bool
    isAutogen: bool
    isTailored: bool
    hasIocs: bool
    createdAt: datetime
    updatedAt: datetime
    datePublished: date
    dateFirstSeen: date
    dateLastSeen: date
    evaluation: Apt_Threat_Evaluation_DTO
    threatActor: Apt_Threat_Threat_Actor_DTO
    title: Optional[ str ] = None
    description: Optional[ str ] = None
    reportNumber: Optional[ str ] = None
    stixGuid: Optional[ str ] = None
    author: Optional[ Dict[ str, Any ] ] = None
    reportRating: Optional[ Apt_Threat_Report_Rating_DTO ] = None
    contacts: List[ Apt_Threat_Contact_DTO ] = field( default_factory=list )
    countries: List[ str ] = field( default_factory=list )
    cveList: List[ Apt_Threat_Cve_DTO ] = field( default_factory=list )
    expertise: List[ str ] = field( default_factory=list )
    files: List[ Apt_Threat_File_DTO ] = field( default_factory=list )
    forumsAccounts: List[ Apt_Threat_Forum_Account_DTO ] = field( default_factory=list )
    history: List[ Apt_Threat_History_DTO ] = field( default_factory=list )
    indicators: List[ Apt_Threat_Indicator_DTO ] = field( default_factory=list )
    indicatorsIds: List[ str ] = field( default_factory=list )
    indicatorMalwareRelationships: List[ Apt_Threat_Indicator_Malware_Relationship_DTO ] = field( default_factory=list )
    indicatorRelationships: List[ Apt_Threat_Indicator_Relationship_DTO ] = field( default_factory=list )
    indicatorToolRelationships: List[ Dict[ str, Any ] ] = field( default_factory=list )
    unreliableIndicators: List[ Any ] = field( default_factory=list )
    labels: List[ str ] = field( default_factory=list )
    langs: List[ str ] = field( default_factory=list )
    malwareList: List[ Apt_Threat_Malware_DTO ] = field( default_factory=list )
    mitreMatrix: List[ Apt_Threat_Mitre_DTO ] = field( default_factory=list )
    regions: List[ str ] = field( default_factory=list )
    relatedThreatActors: List[ Apt_Threat_Related_Threat_Actor_DTO ] = field( default_factory=list )
    reportSeen: List[ str ] = field( default_factory=list )
    sectors: List[ str ] = field( default_factory=list )
    sentForLangs: List[ str ] = field( default_factory=list )
    sourceList: List[ Apt_Threat_Source_DTO ] = field( default_factory=list )
    sources: List[ str ] = field( default_factory=list )
    targetedCompany: List[ str ] = field( default_factory=list )
    targetedCompanyExtended: List[ Apt_Threat_Targeted_Company_DTO ] = field( default_factory=list )
    targetedPartnersAndClients: List[ str ] = field( default_factory=list )
    targetedPartnersAndClientsExtended: List[ Apt_Threat_Targeted_Company_DTO ] = field( default_factory=list )
    toolList: List[ Apt_Threat_Tool_DTO ] = field( default_factory=list )


@dataclass
class Apt_Threat_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Apt_Threat_Item_DTO ] = field( default_factory=list )
