from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateKmsKeyRequest(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group. In your AssociateKmsKey operation, you must specify either the resourceIdentifier
    parameter or the logGroup parameter, but you can't specify both."""

    kms_key_id: str = Field(alias="kmsKeyId")
    """The Amazon Resource Name (ARN) of the KMS key to use when encrypting log data. This must be a symmetric KMS key.
    For more information, see Amazon Resource Names and Using Symmetric and Asymmetric Keys."""

    resource_identifier: Optional[str] = Field(default=UNSET, alias="resourceIdentifier")
    """Specifies the target for this operation. You must specify one of the following: Specify the following ARN to have
    future GetQueryResults operations in this account encrypt the results with the specified KMS key. Replace REGION and
    ACCOUNT_ID with your Region and account ID. arn:aws:logs:REGION:ACCOUNT_ID:query-result:* Specify the ARN of a log
    group to have CloudWatch Logs use the KMS key to encrypt log events that are ingested and stored by that log group.
    The log group ARN must be in the following format. Replace REGION and ACCOUNT_ID with your Region and account ID.
    arn:aws:logs:REGION:ACCO"""


class AssociateKmsKeyRequestDict(TypedDict):
    log_group_name: NotRequired[str]
    kms_key_id: str
    resource_identifier: NotRequired[str]
