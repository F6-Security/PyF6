# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

TI generator info.
"""
from dataclasses import dataclass
import logging
from typing import Union, Optional, Dict, Any

from ..const import CollectionConsts, TechnicalConsts
from .base import GeneratorInfo


logger = logging.getLogger(TechnicalConsts.logger_name)

__all__ = ["TIGeneratorInfo"]


@dataclass(order=True)
class TIGeneratorInfo(GeneratorInfo):
    apply_hunting_rules: Union[int, str, None] = None
    is_tailored: Union[int, str, None] = None
    parse_events: Optional[bool] = None
    params: Optional[Dict[str, Any]] = None

    def _validate_default_fields(self, collections_info=CollectionConsts.TI_COLLECTIONS_INFO):
        super()._validate_default_fields(collections_info=CollectionConsts.TI_COLLECTIONS_INFO)
        try:
            if self.collection_name in CollectionConsts.TI_DEPRECATED_COLLECTIONS.keys():
                raise DeprecationWarning
        except DeprecationWarning as e:
            logger.exception(("Collection '{}' is deprecated.".format(self.collection_name)))

        if self.apply_hunting_rules is not None:
            try:
                if self.apply_hunting_rules not in [0, 1]:
                    raise BaseException
            except BaseException as e:
                logger.exception("Wrong apply_hunting_rules input it should be '0' or '1'")

        if self.is_tailored is not None:
            try:
                if self.is_tailored not in [0, 1]:
                    raise ValueError
            except ValueError:
                logger.exception("Wrong is_tailored input, it should be '0' or '1'.")

        if self.params is not None:
            pass
        else:
            self.params = {}
