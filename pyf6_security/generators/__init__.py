# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

Feed generators and Parser for all F6 products.

    base  ->  FeedGenerator           (base pagination loop)
              Parser                  (API response wrapper with parse/IOC methods)
    ti    ->  TIUpdateFeedGenerator
              TISearchFeedGenerator
    drp   ->  DPRUpdateFeedGenerator
    asm   ->  ASMUpdateFeedGenerator
"""
from .base import FeedGenerator, Parser
from .ti import TIUpdateFeedGenerator, TISearchFeedGenerator
from .drp import DPRUpdateFeedGenerator
from .asm import ASMUpdateFeedGenerator


__all__ = [
    "FeedGenerator",
    "Parser",
    "TIUpdateFeedGenerator",
    "TISearchFeedGenerator",
    "DPRUpdateFeedGenerator",
    "ASMUpdateFeedGenerator",
]
