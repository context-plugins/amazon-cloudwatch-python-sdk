from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateLookupTableResponse(SdkBaseModel):
    lookup_table_arn: Optional[str] = Field(default=UNSET, alias="lookupTableArn")
    """The ARN of the lookup table that was updated."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The time when the lookup table was last updated, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""


class UpdateLookupTableResponseDict(TypedDict):
    lookup_table_arn: NotRequired[str]
    last_updated_time: NotRequired[int]
