# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/suspicious_payment: response DTOs.
"""
from typing import Any, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Compromised_Suspicious_Payment_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str = ""
    credibility: int = 0
    reliability: int = 0
    severity: str = ""
    tlp: str = ""
    ttl: Optional[ int ] = None


@dataclass
class Compromised_Suspicious_Payment_Iban_DTO( Response_Mixin ):
    number: str = ""
    bank: str = ""
    country: str = ""


@dataclass
class Compromised_Suspicious_Payment_Malware_DTO( Response_Mixin ):
    id: str = ""
    name: str = ""


@dataclass
class Compromised_Suspicious_Payment_Threat_Actor_DTO( Response_Mixin ):
    id: str = ""
    name: str = ""


@dataclass
class Compromised_Suspicious_Payment_Event_DTO( Response_Mixin ):
    id: str
    dateDetected: datetime
    datePublished: datetime
    source: str
    sourceType: str
    sourceLink: str = ""
    tags: Optional[ List[ Any ] ] = None
    malware: Optional[ Compromised_Suspicious_Payment_Malware_DTO ] = None
    threatActor: Optional[ Compromised_Suspicious_Payment_Threat_Actor_DTO ] = None


@dataclass
class Compromised_Suspicious_Payment_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    type: str
    value: str
    service: str
    serviceType: str
    dateFirstSeen: datetime
    dateLastSeen: datetime
    dateFirstPublished: datetime
    dateLastPublished: datetime
    eventsCount: int
    evaluation: Compromised_Suspicious_Payment_Evaluation_DTO
    bankCard: str = ""
    country: str = ""
    iban: Optional[ Compromised_Suspicious_Payment_Iban_DTO ] = None
    events: List[ Compromised_Suspicious_Payment_Event_DTO ] = field( default_factory=list )


@dataclass
class Compromised_Suspicious_Payment_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Compromised_Suspicious_Payment_Item_DTO ] = field( default_factory=list )
