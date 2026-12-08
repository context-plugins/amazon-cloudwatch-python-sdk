from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LookupTableConfiguration(SdkBaseModel):
    table_name: str = Field(alias="tableName")
    """The name of the lookup table to create or update with query results. The name can contain only alphanumeric
    characters and underscores."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants permissions to create or update the lookup table with query results."""

    description: Optional[str] = UNSET
    """A description of the lookup table."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ARN of the KMS key to use to encrypt the lookup table data. If you don't specify a key, the data is encrypted
    with an Amazon Web Services-owned key."""

    tags: Optional[dict[str, str]] = UNSET
    """Key-value pairs to associate with the lookup table for resource management and cost allocation. The service
    applies tags only during initial table creation."""


class LookupTableConfigurationDict(TypedDict):
    table_name: str
    role_arn: str
    description: NotRequired[str]
    kms_key_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
