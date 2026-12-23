# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6
"""
import logging
from dataclasses import fields, is_dataclass
from datetime import date, datetime
from typing import Any, ClassVar, Dict, Type, TypeVar, Union, get_type_hints

from .descriptors import Base_Descriptor, parse_date, parse_datetime


logger = logging.getLogger( __name__ )

QUERY_DATETIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
QUERY_DATE_FORMAT = "%Y-%m-%d"

Response_T = TypeVar( "Response_T", bound="Response_Mixin" )


class Query_Mixin:
    # field name -> request parameter name, e.g. { "threatActor": "tags[threat_actor][]" }
    ALIASES: ClassVar[ Dict[ str, str ] ] = {}

    def to_params( self ) -> Dict[ str, Any ]:
        """Request parameters: None values are omitted, datetimes are formatted as "%Y-%m-%dT%H:%M:%SZ", dates as "%Y-%m-%d"."""
        params = {}  # type: Dict[ str, Any ]
        for field in fields( self ):
            value = getattr( self, field.name )
            if value is None:
                continue
            if isinstance( value, datetime ):
                value = value.strftime( QUERY_DATETIME_FORMAT )
            elif isinstance( value, date ):
                value = value.strftime( QUERY_DATE_FORMAT )
            params[ self.ALIASES.get( field.name, field.name ) ] = value
        return params


class Response_Mixin:
    # field name -> key in the API response, e.g. { "class_": "class" }
    ALIASES: ClassVar[ Dict[ str, str ] ] = {}

    @classmethod
    def from_dict( cls: Type[ Response_T ], data: Dict[ str, Any ] ) -> Response_T:
        """
        Create the model from an API response dict. Unknown keys are ignored, nested models are created
        by the field annotations, ISO 8601 strings in date/datetime fields are parsed.
        Fields with a descriptor get the raw value: the descriptor processes it itself.
        """
        hints = get_type_hints( cls )
        kwargs = {}  # type: Dict[ str, Any ]
        for field in fields( cls ):
            key = cls.ALIASES.get( field.name, field.name )
            if key not in data:
                continue
            value = data[ key ]
            if not isinstance( vars( cls ).get( field.name ), Base_Descriptor ):
                value = _convert( hints[ field.name ], value )
            kwargs[ field.name ] = value
        return cls( **kwargs )


def _convert( annotation: Any, value: Any ) -> Any:
    if value is None:
        return None
    origin = getattr( annotation, "__origin__", None )
    args = getattr( annotation, "__args__", () )
    if origin is Union:
        # Optional[ X ]
        return _convert( next( arg for arg in args if arg is not type( None ) ), value )
    if origin is list:
        return [ _convert( args[ 0 ], item ) for item in value ]
    if origin is dict:
        return { key: _convert( args[ 1 ], item ) for key, item in value.items() }
    if is_dataclass( annotation ) and issubclass( annotation, Response_Mixin ) and isinstance( value, dict ):
        return annotation.from_dict( value )
    if annotation is datetime and isinstance( value, str ):
        try:
            return parse_datetime( value )
        except ValueError:
            # The API returns "" or "-" for unknown dates; degrade to None but keep a
            # trace so genuinely malformed values are not silently swallowed.
            logger.debug( "Could not parse datetime from %r, using None.", value )
            return None
    if annotation is date and isinstance( value, str ):
        try:
            return parse_date( value )
        except ValueError:
            logger.debug( "Could not parse date from %r, using None.", value )
            return None
    return value
