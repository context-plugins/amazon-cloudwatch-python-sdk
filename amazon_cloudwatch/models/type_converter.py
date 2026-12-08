from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .type_converter_entry import TypeConverterEntry, TypeConverterEntryDict


class TypeConverter(SdkBaseModel):
    entries: list[TypeConverterEntry]
    """An array of TypeConverterEntry objects, where each object contains the information about one field to change the
    type of."""


class TypeConverterDict(TypedDict):
    entries: list[TypeConverterEntryDict]
