from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLookupTableRequest(SdkBaseModel):
    lookup_table_name: str = Field(alias="lookupTableName")
    """The name of the lookup table. The name must be unique within your account and Region. The name can contain only
    alphanumeric characters and underscores, and can be up to 256 characters long."""

    description: Optional[str] = UNSET
    """A description of the lookup table. The description can be up to 1024 characters long."""

    table_body: Optional[str] = Field(default=UNSET, alias="tableBody")
    """The CSV content of the lookup table. The first row must be a header row with column names. The content must use
    UTF-8 encoding and not exceed 10 MB. You must specify either tableBody or queryId, but not both."""

    query_id: Optional[str] = Field(default=UNSET, alias="queryId")
    """The ID of a completed or cancelled CloudWatch Logs query whose results populate the lookup table. A cancelled
    query populates the table with the partial results that were available when the query was stopped. You must specify
    either tableBody or queryId, but not both."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ARN of the KMS key to use to encrypt the lookup table data. If you don't specify a key, the data is encrypted
    with an Amazon Web Services-owned key."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of key-value pairs to associate with the lookup table. You can associate as many as 50 tags with a lookup
    table. Tags can help you organize and categorize your resources."""


class CreateLookupTableRequestDict(TypedDict):
    lookup_table_name: str
    description: NotRequired[str]
    table_body: NotRequired[str]
    query_id: NotRequired[str]
    kms_key_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
