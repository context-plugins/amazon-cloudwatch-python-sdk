from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLookupTableRequest(SdkBaseModel):
    lookup_table_arn: str = Field(alias="lookupTableArn")
    """The ARN of the lookup table to delete."""


class DeleteLookupTableRequestDict(TypedDict):
    lookup_table_arn: str
