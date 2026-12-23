# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/reaper: response DTOs.
"""
from typing import Any, ClassVar, Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin


@dataclass
class Compromised_Reaper_Evaluation_DTO( Response_Mixin ):
    admiraltyCode: str
    credibility: int
    reliability: int
    severity: str
    tlp: str
    ttl: Optional[ int ] = None


@dataclass
class Compromised_Reaper_Picture_DTO( Response_Mixin ):
    picture: str
    picture_body: str = ""


@dataclass
class Compromised_Reaper_Quote_DTO( Response_Mixin ):
    quote: str
    quote_author: str


@dataclass
class Compromised_Reaper_Translation_DTO( Response_Mixin ):
    # language -> translated text, e.g. { "en": "..." }
    message: Dict[ str, str ] = field( default_factory=dict )
    topic: Dict[ str, str ] = field( default_factory=dict )


@dataclass
class Compromised_Reaper_Item_DTO( Response_Mixin ):
    ALIASES: ClassVar[ Dict[ str, str ] ] = { "datetime_": "datetime" }

    id: str
    seqUpdate: int
    update_timestamp_long: int
    forum: str
    domain: str
    url: str
    thread_id: str
    topic: str
    topic_hash: str
    nickname: str
    first_post: bool
    message: str
    clear_message: str
    message_hash: str
    datetime_: datetime
    upload_time: datetime
    topic_info: Optional[ str ] = None
    last_post: Optional[ str ] = None
    message_len: Optional[ int ] = None
    message_lang: Optional[ str ] = None
    unhide_message: Optional[ str ] = None
    update_datetime_alert: Optional[ datetime ] = None
    evaluation: Optional[ Compromised_Reaper_Evaluation_DTO ] = None
    isFavourite: bool = False
    isHidden: bool = False
    categories: List[ str ] = field( default_factory=list )
    display_options: List[ Any ] = field( default_factory=list )
    highlight: Dict[ str, List[ str ] ] = field( default_factory=dict )
    lang: List[ str ] = field( default_factory=list )
    pictures: List[ Compromised_Reaper_Picture_DTO ] = field( default_factory=list )
    quotes: List[ Compromised_Reaper_Quote_DTO ] = field( default_factory=list )
    # present only for translated posts
    translation: Optional[ Compromised_Reaper_Translation_DTO ] = None


@dataclass
class Compromised_Reaper_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    items: List[ Compromised_Reaper_Item_DTO ] = field( default_factory=list )
