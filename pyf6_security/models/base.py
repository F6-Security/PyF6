# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

Base generator info: shared input validation.
"""
from dataclasses import dataclass
from typing import Union, Optional, Dict, Any

from ..utils import Validator


__all__ = ["GeneratorInfo"]


@dataclass(order=True)
class GeneratorInfo(object):
    #sys
    session_type: str
    collection_name: str
    
    #api params
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    query: Optional[str] = None
    limit: Union[str, int, None] = None

    #mapping
    keys: Optional[Dict[Any, str]] = None
    iocs_keys: Optional[Dict] = None

    #sys
    ignore_validation: Optional[bool] = False

    def _validate_default_fields(self, collections_info=None) -> None:
        """
        Function for field validation. This function must always be called in __post_init__.
        """
        if self.ignore_validation:
            return

        Validator.validate_collection_name(self.collection_name, method=self.session_type)
        # collections_info may be None (base class instantiated directly) or lack the
        # collection key; degrade to no format constraint instead of raising AttributeError.
        date_formats = (collections_info or {}).get(self.collection_name, {}).get("date_formats")
        if date_formats:
            if self.date_from:
                Validator.validate_date_format(
                    date=self.date_from,
                    formats=date_formats
                )
            if self.date_to:
                Validator.validate_date_format(
                    date=self.date_to,
                    formats=date_formats
                )

        if self.limit:
            int(self.limit)

    def __post_init__(self) -> None:
        """
        This function is called after __init__ and is used to validate input data.
        """
        self._validate_default_fields()
