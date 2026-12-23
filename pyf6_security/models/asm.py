# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

ASM generator info.
"""
from dataclasses import dataclass
from typing import Union

from ..const import CollectionConsts
from .base import GeneratorInfo


__all__ = ["ASMGeneratorInfo"]


@dataclass(order=True)
class ASMGeneratorInfo(GeneratorInfo):
    company_id: Union[str, int, None] = None

    def _validate_default_fields(self, collections_info=CollectionConsts.ASM_COLLECTIONS_INFO):
        super()._validate_default_fields(collections_info=CollectionConsts.ASM_COLLECTIONS_INFO)
