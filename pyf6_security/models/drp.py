# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

DRP generator info.
"""
from dataclasses import dataclass
from typing import Union, Optional, List

from ..const import CollectionConsts
from .base import GeneratorInfo


__all__ = ["DRPGeneratorInfo"]


@dataclass(order=True)
class DRPGeneratorInfo(GeneratorInfo):
    violationType: Optional[Union[List[int], List[str]]] = None
    section: Optional[Union[List[int], List[str]]] = None

    def _validate_default_fields(self, collections_info=CollectionConsts.DRP_COLLECTIONS_INFO):
        super()._validate_default_fields(collections_info=CollectionConsts.DRP_COLLECTIONS_INFO)
