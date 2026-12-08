from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_index import FieldIndex, FieldIndexDict


class DescribeFieldIndexesResponse(SdkBaseModel):
    field_indexes: Optional[list[FieldIndex]] = Field(default=UNSET, alias="fieldIndexes")
    """An array containing the field index information."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeFieldIndexesResponseDict(TypedDict):
    field_indexes: NotRequired[list[FieldIndexDict]]
    next_token: NotRequired[str]
