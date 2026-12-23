# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

apt/threat: query parameters DTO.
"""
from typing import ClassVar, Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass

from ....mixins import Query_Mixin
from ....descriptors import Bounded_Int


# limit=10&seqUpdate=0&df=2026-10-10&dt=2026-10-20

@dataclass
class Apt_Threat_Q_DTO( Query_Mixin ):
    ALIASES: ClassVar[ Dict[ str, str ] ] = { "threatActor": "tags[threat_actor][]" }

    limit: int = Bounded_Int( default=10, gt=0, lt=1000 )
    seqUpdate: int = Bounded_Int( default=0, ge=0 )
    df: Optional[ datetime ] = None
    dt: Optional[ datetime ] = None
    q: Optional[ str ] = None
    # threat actor names, e.g. ["Rezet"]
    threatActor: Optional[ List[ str ] ] = None
