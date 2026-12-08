from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateKmsKeyRequest(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group. In your DisassociateKmsKey operation, you must specify either the resourceIdentifier
    parameter or the logGroup parameter, but you can't specify both."""

    resource_identifier: Optional[str] = Field(default=UNSET, alias="resourceIdentifier")
    """Specifies the target for this operation. You must specify one of the following: Specify the ARN of a log group to
    stop having CloudWatch Logs use the KMS key to encrypt log events that are ingested and stored by that log group.
    After you run this operation, CloudWatch Logs encrypts ingested log events with the default CloudWatch Logs method.
    The log group ARN must be in the following format. Replace REGION and ACCOUNT_ID with your Region and account ID.
    arn:aws:logs:REGION:ACCOUNT_ID:log-group:LOG_GROUP_NAME Specify the following ARN to stop using this key to encrypt
    the results of future Star"""


class DisassociateKmsKeyRequestDict(TypedDict):
    log_group_name: NotRequired[str]
    resource_identifier: NotRequired[str]
