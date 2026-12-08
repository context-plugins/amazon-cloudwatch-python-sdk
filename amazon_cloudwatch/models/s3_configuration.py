from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Configuration(SdkBaseModel):
    destination_identifier: str = Field(alias="destinationIdentifier")
    """The Amazon S3 URI where query results are delivered. Must be a valid S3 URI format."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants permissions to write query results to the specified Amazon S3 destination."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="ownerAccountId")
    """The Amazon Web Services accountId for the bucket owning account."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Resource Name (ARN) of the KMS encryption key. Must belong to the same Amazon Web Services Region as
    the destination Amazon S3 bucket."""


class S3ConfigurationDict(TypedDict):
    destination_identifier: str
    role_arn: str
    owner_account_id: NotRequired[str]
    kms_key_id: NotRequired[str]
