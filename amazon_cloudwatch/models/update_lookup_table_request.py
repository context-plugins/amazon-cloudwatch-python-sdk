from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateLookupTableRequest(SdkBaseModel):
    lookup_table_arn: str = Field(alias="lookupTableArn")
    """The ARN of the lookup table to update."""

    description: Optional[str] = UNSET
    """An updated description of the lookup table."""

    table_body: Optional[str] = Field(default=UNSET, alias="tableBody")
    """The new CSV content to replace the existing data. The first row must be a header row with column names. The
    content must use UTF-8 encoding and not exceed 10 MB. You must specify either tableBody or queryId, but not both."""

    query_id: Optional[str] = Field(default=UNSET, alias="queryId")
    """The ID of a completed or cancelled CloudWatch Logs query whose results replace the lookup table content. A
    cancelled query replaces the content with the partial results that were available when the query was stopped. You
    must specify either tableBody or queryId, but not both."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ARN of the KMS key to use to encrypt the lookup table data. You can use this parameter to add, update, or
    remove the KMS key. To remove the KMS key and use an Amazon Web Services-owned key instead, specify an empty
    string."""


class UpdateLookupTableRequestDict(TypedDict):
    lookup_table_arn: str
    description: NotRequired[str]
    table_body: NotRequired[str]
    query_id: NotRequired[str]
    kms_key_id: NotRequired[str]
