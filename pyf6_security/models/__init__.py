# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

Generator info models for all F6 products.

    base  ->  GeneratorInfo     (base dataclass with shared validation)
    ti    ->  TIGeneratorInfo
    drp   ->  DRPGeneratorInfo
    asm   ->  ASMGeneratorInfo
"""
from .base import GeneratorInfo
from .ti import TIGeneratorInfo
from .drp import DRPGeneratorInfo
from .asm import ASMGeneratorInfo


__all__ = [
    "GeneratorInfo",
    "TIGeneratorInfo",
    "DRPGeneratorInfo",
    "ASMGeneratorInfo",
]
