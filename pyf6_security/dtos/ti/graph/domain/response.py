# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

graph/domain: response DTOs.
"""
from typing import List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Graph_Domain_Whois_Parsed_DTO( Response_Mixin ):
    # WHOIS attributes parsed from the raw response, every attribute is a list (empty when absent)
    domain_name: List[ str ] = field( default_factory=list )
    registrar: List[ str ] = field( default_factory=list )
    status: List[ str ] = field( default_factory=list )
    creation_date: List[ datetime ] = field( default_factory=list )
    updated_date: List[ datetime ] = field( default_factory=list )
    expiration_date: List[ datetime ] = field( default_factory=list )
    name: List[ str ] = field( default_factory=list )
    org: List[ str ] = field( default_factory=list )
    email: List[ str ] = field( default_factory=list )
    phone: List[ str ] = field( default_factory=list )
    address: List[ str ] = field( default_factory=list )
    city: List[ str ] = field( default_factory=list )
    state: List[ str ] = field( default_factory=list )
    zipcode: List[ str ] = field( default_factory=list )
    country: List[ str ] = field( default_factory=list )
    nameServers: List[ str ] = field( default_factory=list )
    whoisServer: List[ str ] = field( default_factory=list )


@dataclass
class Graph_Domain_Whois_DTO( Response_Mixin ):
    # 1 - registry WHOIS server, 2 - registrar WHOIS server
    level: int
    server: str
    md5: str
    # raw WHOIS server response
    response: str
    checkedAt: Optional[ bool ] = None
    parsed: Optional[ Graph_Domain_Whois_Parsed_DTO ] = None


@dataclass
class Graph_Domain_R_DTO( Response_Mixin ):
    id: str
    domain: str
    zone: str
    isSld: bool
    # second-level domain for subdomains, "" when the domain is itself an SLD
    sld: str = ""
    createdAt: Optional[ datetime ] = None
    updatedAt: Optional[ datetime ] = None
    whois: List[ Graph_Domain_Whois_DTO ] = field( default_factory=list )
