# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

osi/git_repository: response DTOs.
"""
from typing import Any, ClassVar, Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Osi_Git_Repository_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Osi_Git_Repository_Rule_DTO( Response_Mixin ):
    ALIASES: ClassVar[ Dict[ str, str ] ] = { "rule": "Rule", "detected": "Detected" }

    rule: Optional[ str ] = None
    detected: Optional[ datetime ] = None


@dataclass
class Osi_Git_Repository_Contributor_DTO( Response_Mixin ):
    authorName: Optional[ str ] = None
    authorEmail: Optional[ str ] = None
    authorEmailDomain: Optional[ str ] = None


@dataclass
class Osi_Git_Repository_Number_Of_DTO( Response_Mixin ):
    contributors: int = 0
    files: int = 0


@dataclass
class Osi_Git_Repository_Bind_DTO( Response_Mixin ):
    bindBy: Optional[ str ] = None
    companyId: Optional[ int ] = None
    ruleId: Optional[ int ] = None
    type: Optional[ str ] = None
    data: Optional[ str ] = None
    dateDetected: Optional[ datetime ] = None


@dataclass
class Osi_Git_Repository_Revision_Info_DTO( Response_Mixin ):
    authorName: Optional[ str ] = None
    authorEmail: Optional[ str ] = None
    timestamp: Optional[ int ] = None


@dataclass
class Osi_Git_Repository_Revision_DTO( Response_Mixin ):
    hash: str
    info: Optional[ Osi_Git_Repository_Revision_Info_DTO ] = None
    bind: List[ Osi_Git_Repository_Bind_DTO ] = field( default_factory=list )
    data: Optional[ Dict[ str, Dict[ str, List[ str ] ] ] ] = None


@dataclass
class Osi_Git_Repository_File_DTO( Response_Mixin ):
    ALIASES: ClassVar[ Dict[ str, str ] ] = { "branchName": "BranchName" }

    id: str
    seqUpdate: int
    name: str
    url: str
    source: Optional[ str ] = None
    dateCreated: Optional[ datetime ] = None
    dateDetected: Optional[ datetime ] = None
    dateUpdated: Optional[ datetime ] = None
    dataFound: List[ str ] = field( default_factory=list )
    matchesType: List[ str ] = field( default_factory=list )
    matchesTypeCount: Dict[ str, int ] = field( default_factory=dict )
    rules: Dict[ str, Osi_Git_Repository_Rule_DTO ] = field( default_factory=dict )
    revisions: List[ Osi_Git_Repository_Revision_DTO ] = field( default_factory=list )
    # file paths inside the branch, e.g. ["blob/master/docker-compose.yml"]
    branchName: List[ str ] = field( default_factory=list )
    evaluation: Optional[ Osi_Git_Repository_Evaluation_DTO ] = None


@dataclass
class Osi_Git_Repository_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    name: str
    source: str
    evaluation: Osi_Git_Repository_Evaluation_DTO
    dateCreated: Optional[ datetime ] = None
    dateDetected: Optional[ datetime ] = None
    dateDetectedClient: Optional[ datetime ] = None
    contributors: List[ Osi_Git_Repository_Contributor_DTO ] = field( default_factory=list )
    numberOf: Optional[ Osi_Git_Repository_Number_Of_DTO ] = None
    files: List[ Osi_Git_Repository_File_DTO ] = field( default_factory=list )
    dataFound: Dict[ str, int ] = field( default_factory=dict )
    matchesTypes: List[ str ] = field( default_factory=list )
    bindData: List[ str ] = field( default_factory=list )
    bindRules: List[ int ] = field( default_factory=list )
    relations: Dict[ str, str ] = field( default_factory=dict )
    relationsDetect: Dict[ str, Osi_Git_Repository_Rule_DTO ] = field( default_factory=dict )
    rulesLastUpd: Optional[ Any ] = None
    isFavourite: bool = False
    isHidden: bool = False
    isIgnore: bool = False
    favouriteForCompanies: List[ Any ] = field( default_factory=list )
    hideForCompanies: List[ Any ] = field( default_factory=list )
    ignoreForCompanies: List[ Any ] = field( default_factory=list )


@dataclass
class Osi_Git_Repository_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Osi_Git_Repository_Item_DTO ] = field( default_factory=list )
