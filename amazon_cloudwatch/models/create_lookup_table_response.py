from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLookupTableResponse(SdkBaseModel):
    lookup_table_arn: Optional[str] = Field(default=UNSET, alias="lookupTableArn")
    """The ARN of the lookup table that was created."""

    created_at: Optional[int] = Field(default=UNSET, alias="createdAt")
    """The time when the lookup table was created, expressed as the number of milliseconds after Jan 1, 1970 00:00:00
    UTC."""


class CreateLookupTableResponseDict(TypedDict):
    lookup_table_arn: NotRequired[str]
    created_at: NotRequired[int]
