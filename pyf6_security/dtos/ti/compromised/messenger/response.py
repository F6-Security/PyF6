# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

compromised/messenger: response DTOs.
"""
from typing import Any, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

from ....mixins import Response_Mixin
from ....descriptors import Date_Or_None


@dataclass
class Compromised_Messenger_Avatar_DTO( Response_Mixin ):
    id: Optional[ str ] = None
    sha256: str = ""
    # API returns "" when the date is unknown
    detected_date: Optional[ datetime ] = Date_Or_None( datetime )


@dataclass
class Compromised_Messenger_Author_DTO( Response_Mixin ):
    id: int
    type: str
    userName: str = ""
    firstName: str = ""
    lastName: str = ""
    avatar: Optional[ Compromised_Messenger_Avatar_DTO ] = None


@dataclass
class Compromised_Messenger_Chat_About_DTO( Response_Mixin ):
    value: str
    detected_date: datetime


@dataclass
class Compromised_Messenger_Chat_Stat_DTO( Response_Mixin ):
    id: int
    name: str
    title: str
    type: str
    messageNum: int
    userNum: int
    # API returns "-" when chat stats are unavailable; any unparseable value becomes None
    firstMessageDate: Optional[ datetime ] = Date_Or_None( datetime )
    lastMessageDate: Optional[ datetime ] = Date_Or_None( datetime )
    avatar: Optional[ Compromised_Messenger_Avatar_DTO ] = None
    about: List[ Compromised_Messenger_Chat_About_DTO ] = field( default_factory=list )


@dataclass
class Compromised_Messenger_Edit_DTO( Response_Mixin ):
    message: str
    detected_date: datetime
    message_translated: str = ""


@dataclass
class Compromised_Messenger_Media_DTO( Response_Mixin ):
    name: str = ""
    type: str = ""
    size: int = 0


@dataclass
class Compromised_Messenger_Item_DTO( Response_Mixin ):
    id: str
    seqUpdate: int
    name: str
    messageId: int
    messageTs: datetime
    message: str
    isReply: bool
    lastEditTs: datetime
    author: Compromised_Messenger_Author_DTO
    chatStat: Compromised_Messenger_Chat_Stat_DTO
    media: Compromised_Messenger_Media_DTO
    translatedMessage: str = ""
    repliedMessage: Optional[ Any ] = None
    # "" if the message was not deleted, otherwise deletion datetime
    deleted: str = ""
    selected: bool = False
    edits: List[ Compromised_Messenger_Edit_DTO ] = field( default_factory=list )
    highlight: Optional[ List[ str ] ] = None
    rules: Optional[ List[ int ] ] = None


@dataclass
class Compromised_Messenger_R_DTO( Response_Mixin ):
    count: int
    seqUpdate: int
    settings: List[ Any ] = field( default_factory=list )
    items: List[ Compromised_Messenger_Item_DTO ] = field( default_factory=list )
