from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutDestinationRequest(SdkBaseModel):
    destination_name: str = Field(alias="destinationName")
    """A name for the destination."""

    target_arn: str = Field(alias="targetArn")
    """The ARN of an Amazon Kinesis stream to which to deliver matching log events."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of an IAM role that grants CloudWatch Logs permissions to call the Amazon Kinesis PutRecord operation on
    the destination stream."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional list of key-value pairs to associate with the resource. For more information about tagging, see
    Tagging Amazon Web Services resources"""


class PutDestinationRequestDict(TypedDict):
    destination_name: str
    target_arn: str
    role_arn: str
    tags: NotRequired[dict[str, str]]
