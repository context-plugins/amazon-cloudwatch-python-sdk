from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetLookupTableResponse(SdkBaseModel):
    lookup_table_arn: Optional[str] = Field(default=UNSET, alias="lookupTableArn")
    """The ARN of the lookup table."""

    lookup_table_name: Optional[str] = Field(default=UNSET, alias="lookupTableName")
    """The name of the lookup table."""

    description: Optional[str] = UNSET
    """The description of the lookup table."""

    table_body: Optional[str] = Field(default=UNSET, alias="tableBody")
    """The full CSV content of the lookup table."""

    size_bytes: Optional[int] = Field(default=UNSET, alias="sizeBytes")
    """The size of the lookup table in bytes."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The time when the lookup table was last updated, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ARN of the KMS key used to encrypt the lookup table data, if applicable."""


class GetLookupTableResponseDict(TypedDict):
    lookup_table_arn: NotRequired[str]
    lookup_table_name: NotRequired[str]
    description: NotRequired[str]
    table_body: NotRequired[str]
    size_bytes: NotRequired[int]
    last_updated_time: NotRequired[int]
    kms_key_id: NotRequired[str]
