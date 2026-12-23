# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

Validating descriptors for dataclass DTO fields.

A descriptor is used as the field default:

    @dataclass
    class Q_DTO( Query_Mixin ):
        limit: int = Bounded_Int( default=100, gt=0, lt=1000 )

The dataclass ``__init__`` assigns every field, so the value is checked on creation and on every later assignment.
A descriptor without ``default`` makes the field required.
"""
from dataclasses import MISSING
from datetime import date, datetime
from typing import Any, Optional

from ..exception import InputException


class Base_Descriptor:

    def __init__( self, *, default: Any = MISSING ) -> None:
        self.default = default
        self.name = ""

    def __set_name__( self, owner: type, name: str ) -> None:
        self.name = name

    def __get__( self, obj: Any, objtype: Optional[ type ] = None ) -> Any:
        if obj is None:
            # dataclass reads the default from the class attribute, AttributeError means "no default"
            if self.default is MISSING:
                raise AttributeError( self.name )
            return self.default
        try:
            return obj.__dict__[ self.name ]
        except KeyError:
            raise AttributeError( self.name ) from None

    def __set__( self, obj: Any, value: Any ) -> None:
        obj.__dict__[ self.name ] = self.process( value )

    def process( self, value: Any ) -> Any:
        return value


class Bounded_Int( Base_Descriptor ):
    """Integer with optional bounds. None is accepted only when the default is None."""

    def __init__(
        self,
        *,
        default: Any = MISSING,
        gt: Optional[ int ] = None,
        ge: Optional[ int ] = None,
        lt: Optional[ int ] = None,
        le: Optional[ int ] = None,
    ) -> None:
        super().__init__( default=default )
        self.gt, self.ge, self.lt, self.le = gt, ge, lt, le

    def process( self, value: Any ) -> Any:
        if value is None and self.default is None:
            return None
        if isinstance( value, bool ) or not isinstance( value, int ):
            raise InputException( f"{ self.name } must be an integer, got { repr( value ) }" )
        if self.gt is not None and not value > self.gt:
            raise InputException( f"{ self.name } must be greater than { self.gt }, got { value }" )
        if self.ge is not None and not value >= self.ge:
            raise InputException( f"{ self.name } must be greater than or equal to { self.ge }, got { value }" )
        if self.lt is not None and not value < self.lt:
            raise InputException( f"{ self.name } must be less than { self.lt }, got { value }" )
        if self.le is not None and not value <= self.le:
            raise InputException( f"{ self.name } must be less than or equal to { self.le }, got { value }" )
        return value


class One_Of( Base_Descriptor ):
    """Value from a fixed set. None is accepted only when the default is None."""

    def __init__( self, *choices: Any, default: Any = MISSING ) -> None:
        super().__init__( default=default )
        self.choices = choices

    def process( self, value: Any ) -> Any:
        if value is None and self.default is None:
            return None
        if value not in self.choices:
            raise InputException( f"{ self.name } must be one of { ', '.join( map( repr, self.choices ) ) }, got { repr( value ) }" )
        return value


class Date_Or_None( Base_Descriptor ):
    """
    Optional date or datetime. ISO 8601 strings are parsed, a value which cannot be parsed becomes None:
    the API returns "" or "-" for unknown dates.
    """

    def __init__( self, kind: type = datetime ) -> None:
        super().__init__( default=None )
        self.kind = kind

    def process( self, value: Any ) -> Any:
        if isinstance( value, self.kind ):
            return value
        if isinstance( value, str ):
            try:
                return parse_date( value ) if self.kind is date else parse_datetime( value )
            except ValueError:
                return None
        return None


def parse_datetime( value: str ) -> datetime:
    """ISO 8601 string -> datetime, "Z" suffix is supported."""
    return datetime.fromisoformat( value.replace( "Z", "+00:00" ) )


def parse_date( value: str ) -> date:
    """ISO 8601 date or datetime string -> date."""
    return parse_datetime( value ).date()
