# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

apt/threat_actor: response DTOs.
"""
from typing import List, Optional
from datetime import date, datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Apt_Threat_Actor_Author_DTO( Response_Mixin ):
    id: str


@dataclass
class Apt_Threat_Actor_File_DTO( Response_Mixin ):
    hash: str
    mime: str
    name: str
    size: int


@dataclass
class Apt_Threat_Actor_History_Editor_DTO( Response_Mixin ):
    id: Optional[ str ] = None


@dataclass
class Apt_Threat_Actor_History_DTO( Response_Mixin ):
    date: datetime
    editor: Apt_Threat_Actor_History_Editor_DTO


@dataclass
class Apt_Threat_Actor_Report_Rating_DTO( Response_Mixin ):
    like: List[ str ] = field( default_factory=list )
    dislike: List[ str ] = field( default_factory=list )


@dataclass
class Apt_Threat_Actor_Report_Name_DTO( Response_Mixin ):
    ru: Optional[ str ] = None
    en: Optional[ str ] = None


@dataclass
class Apt_Threat_Actor_Report_DTO( Response_Mixin ):
    id: str
    datePublished: date
    name: Apt_Threat_Actor_Report_Name_DTO
    companyId: List[ str ] = field( default_factory=list )


@dataclass
class Apt_Threat_Actor_Targeted_Company_DTO( Response_Mixin ):
    isExternal: bool
    isPublic: bool
    id: Optional[ str ] = None
    name: Optional[ str ] = None
    tailoredFor: List[ str ] = field( default_factory=list )


@dataclass
class Apt_Threat_Actor_Stat_DTO( Response_Mixin ):
    allIndicatorsCount: int
    allReportsCount: int
    contactsCount: int
    forumsAccountsCount: int
    relatedThreatActorsCount: int
    dateFirstSeen: Optional[ date ] = None
    dateLastSeen: Optional[ date ] = None
    countries: List[ str ] = field( default_factory=list )
    cve: List[ str ] = field( default_factory=list )
    expertise: List[ str ] = field( default_factory=list )
    malware: List[ str ] = field( default_factory=list )
    regions: List[ str ] = field( default_factory=list )
    reports: List[ Apt_Threat_Actor_Report_DTO ] = field( default_factory=list )
    sectors: List[ str ] = field( default_factory=list )
    targetedCompany: List[ str ] = field( default_factory=list )
    targetedCompanyExtended: List[ Apt_Threat_Actor_Targeted_Company_DTO ] = field( default_factory=list )
    targetedPartnersAndClients: List[ str ] = field( default_factory=list )
    targetedPartnersAndClientsExtended: List[ Apt_Threat_Actor_Targeted_Company_DTO ] = field( default_factory=list )


@dataclass
class Apt_Threat_Actor_Threat_Landscape_Option_DTO( Response_Mixin ):
    label: str
    value: str


@dataclass
class Apt_Threat_Actor_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    name: str
    isAPT: bool
    deleted: bool
    hasIocs: bool
    createdAt: datetime
    updatedAt: datetime
    stat: Apt_Threat_Actor_Stat_DTO
    country: Optional[ str ] = None
    description: Optional[ str ] = None
    dateFirstSeen: Optional[ date ] = None
    dateLastSeen: Optional[ date ] = None
    addedToThreatLandscapeFor: Optional[ str ] = None
    stixGuid: Optional[ str ] = None
    author: Optional[ Apt_Threat_Actor_Author_DTO ] = None
    reportRating: Optional[ Apt_Threat_Actor_Report_Rating_DTO ] = None
    seenCount: int = 0
    aliases: List[ str ] = field( default_factory=list )
    files: List[ Apt_Threat_Actor_File_DTO ] = field( default_factory=list )
    goals: List[ str ] = field( default_factory=list )
    history: List[ Apt_Threat_Actor_History_DTO ] = field( default_factory=list )
    labels: List[ str ] = field( default_factory=list )
    langs: List[ str ] = field( default_factory=list )
    reportSeen: List[ str ] = field( default_factory=list )
    roles: List[ str ] = field( default_factory=list )
    sentForLangs: List[ str ] = field( default_factory=list )
    spokenOnLangs: List[ str ] = field( default_factory=list )
    threatLandscapeOptions: List[ Apt_Threat_Actor_Threat_Landscape_Option_DTO ] = field( default_factory=list )


@dataclass
class Apt_Threat_Actor_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Apt_Threat_Actor_Item_DTO ] = field( default_factory=list )
