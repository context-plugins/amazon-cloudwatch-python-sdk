from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLookupTablesRequest(SdkBaseModel):
    lookup_table_name_prefix: Optional[str] = Field(default=UNSET, alias="lookupTableNamePrefix")
    """A prefix to filter lookup tables by name. Only tables whose names start with this prefix are returned. If you
    don't specify a prefix, all tables in the account and Region are returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of lookup tables to return in the response. The default value is 50 and the maximum value is
    100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class DescribeLookupTablesRequestDict(TypedDict):
    lookup_table_name_prefix: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
