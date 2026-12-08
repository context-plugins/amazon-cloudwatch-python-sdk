from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lookup_table import LookupTable, LookupTableDict


class DescribeLookupTablesResponse(SdkBaseModel):
    lookup_tables: Optional[list[LookupTable]] = Field(default=UNSET, alias="lookupTables")
    """An array of structures, where each structure contains metadata about one lookup table."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use when requesting the next set of items."""


class DescribeLookupTablesResponseDict(TypedDict):
    lookup_tables: NotRequired[list[LookupTableDict]]
    next_token: NotRequired[str]
