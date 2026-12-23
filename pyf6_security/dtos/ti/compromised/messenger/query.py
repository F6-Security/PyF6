# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/messenger: query parameters DTO.
"""
from typing import ClassVar, Dict, Optional
from datetime import datetime
from dataclasses import dataclass

from ....mixins import Query_Mixin
from ....descriptors import Bounded_Int


# limit=100&seqUpdate=0&df=2026-10-10&dt=2026-10-20&q=утеч* OR слив*&apply_hunting_rules=1&tags[filterSpam][]=1

@dataclass
class Compromised_Messenger_Q_DTO( Query_Mixin ):
    ALIASES: ClassVar[ Dict[ str, str ] ] = { "filterSpam": "tags[filterSpam][]" }

    limit: int = Bounded_Int( default=100, gt=0, lt=1000 )
    seqUpdate: int = Bounded_Int( default=0, ge=0 )
    df: Optional[ datetime ] = None
    dt: Optional[ datetime ] = None
    q: Optional[ str ] = None
    apply_hunting_rules: Optional[ int ] = Bounded_Int( default=None, ge=0, le=1 )
    filterSpam: Optional[ int ] = Bounded_Int( default=None, ge=0, le=1 )
    # to disable "apply_hunting_rules", use_scroll=0 must be passed explicitly
    use_scroll: Optional[ int ] = Bounded_Int( default=None, ge=0, le=1 )
